"""Reconhece a ROM pelo conteúdo, aplica o patch dela e entrega o jogo só depois de reler e conferir o resultado."""
from hashlib import sha256
import json
from os import fstat, fsync, replace
from pathlib import Path
from shutil import copyfile, copytree, disk_usage
from stat import S_IREAD, S_IWRITE
from time import strftime

from . import melonds, windows
from .pacote import MANIFEST_SHA256
from .patch import BLOCK, apply, fingerprint, noop
from .textos import Problem, say

MANIFEST = 'manifesto.json'
FOLDER = 'Metal Max 2 Reloaded Upgraded'
LABELS = {'JP': 'JP', 'ENG': 'EN', 'BR': 'PT-BR'}             # versão da ROM -> como ela aparece nos nomes
ICON = 'Metal Max 2 Reloaded.ico'
ASSETS = Path(__file__).resolve().parent / 'assets'
EXTENSIONS = ('.nds',)
GAME_CODE = b'TMXJ'
MAX_SIZE = 256 << 20                                         # maior que qualquer cartucho do console: não vale a pena ler
RELEASES = {                                                 # jogos já publicados -> (versão do mod, versão da ROM); a atual também entra
    '61af440ccaa6883fecf96af08c391eea6df99482e43fcdb25aaf73bd3d2f5698': ('1.0.0', 'JP'),
    '4c590e20d5eb7cb5fe963226a832026fab885ad133d7587b2032da4196f16c86': ('1.0.0 (2026-12-29)', 'ENG'),    # saiu com "Drumca"; trocada sem mudar o número
    '3d484cf0553440aa2ae090dd47251d204169990f13e023690f47594df71e9f02': ('1.0.0', 'ENG'),
    '3cbb898e9e991c3ecca9782fba313893dc0dc82e1ca9d08daf29d3b0902ebb4a': ('1.0.0 (2026-12-29)', 'BR'),     # nomes grandes demais no teletransporte
    'f7814275aaf5248b3523ece2002b5bdfada3822d0fe6b7058d774f6d85f2b457': ('1.0.0', 'BR'),
}
OLD_SOURCES = {                                              # ROMs que já serviram de base e foram trocadas por outra de mesmo número -> aviso
    '5030aaa8141c6a71e5ef400698d018fd604f9a2423358f26df5a0cce0c82bb8e': 'bad_old_br',
}
CURRENT, UNKNOWN, UNREADABLE = 'current', 'unknown', 'unreadable'    # respostas de inspect(), além do número de uma versão anterior


class Cancelled(Exception):
    pass


def game_name(version):
    return f'Metal Max 2 Reloaded Upgraded ({LABELS[version]}).nds'    # só ASCII: o melonDS abre pela linha de comando


def folder_name(version=None):
    return f'{FOLDER} ({LABELS[version]})' if version else FOLDER


def installed(folder):
    """Versão do jogo que já está na pasta, ou None."""
    return next((v for v in LABELS if (folder / game_name(v)).is_file()), None)


def inspect(folder, manifest, check=noop, progress=noop):
    """O jogo que já está na pasta: None, CURRENT, UNKNOWN, UNREADABLE ou o número da versão anterior, que dá para atualizar."""
    version = installed(folder)
    if version is None:
        return None
    try:
        with (folder / game_name(version)).open('rb') as file:
            size = file.seek(0, 2)
            file.seek(0)
            digest = fingerprint(file, check, lambda done: progress(done, size))[0] if size <= MAX_SIZE else ''
    except OSError:
        return UNREADABLE
    if digest == manifest['versoes'][version]['resultado']['sha256']:
        return CURRENT
    release, kind = RELEASES.get(digest, (UNKNOWN, version))
    return release if kind == version else UNKNOWN


def read_package(folder, expected=MANIFEST_SHA256):
    """Lê e confere o manifesto e os três patches: (manifesto, {versão: bytes do patch})."""
    try:
        raw = (folder / MANIFEST).read_bytes()
        if sha256(raw).hexdigest() != expected:
            raise Problem('damaged')
        manifest = json.loads(raw)
        deltas = {v: (folder / card['patch']['nome']).read_bytes() for v, card in manifest['versoes'].items()}
    except OSError as exc:
        raise Problem('missing') from exc
    if any(sha256(d).hexdigest() != manifest['versoes'][v]['patch']['sha256'] for v, d in deltas.items()):
        raise Problem('damaged')
    return manifest, deltas


def stamp(info):
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns


def detect(path, manifest, check=noop, progress=noop):
    """(versão, marca do arquivo) pela comparação de tamanho e SHA-256; Problem com o motivo se não for uma das três."""
    if path.suffix.lower() not in EXTENSIONS:
        raise Problem('bad_kind')
    cards = manifest['versoes']
    try:
        with path.open('rb') as file:
            mark = stamp(fstat(file.fileno()))
            header, size, digest = file.read(16), mark[2], ''
            if header[12:16] == GAME_CODE and size <= MAX_SIZE:
                file.seek(0)
                digest, _ = fingerprint(file, check, lambda done: progress(done, size))
            if stamp(fstat(file.fileno())) != mark:
                raise Problem('bad_moved')
    except OSError as exc:
        raise Problem('bad_read') from exc
    for version, card in cards.items():
        if (size, digest) == (card['original']['bytes'], card['original']['sha256']):
            return version, mark
        if digest == card['resultado']['sha256']:
            raise Problem('bad_modded')
    if digest in RELEASES:
        raise Problem('bad_modded')
    if digest in OLD_SOURCES:
        raise Problem(OLD_SOURCES[digest])
    raise Problem('bad_version' if header[12:16] == GAME_CODE else 'bad_game')


def check_game(game, expected, check=noop, progress=noop):
    try:
        with game.open('rb') as file:
            right = file.seek(0, 2) == expected['bytes'] and not file.seek(0) and fingerprint(
                file, check, lambda done: progress(done, expected['bytes']))[0] == expected['sha256']
    except OSError:
        right = False
    if not right:
        raise Problem('other_game')


def make_stage(folder, rom, stage, manifest, deltas, language, emit, progress, check, wanted=None):
    """Monta em stage o jogo e o que o acompanha, relê e confere tudo. Devolve a versão. wanted: a única versão que serve."""
    emit('step_rom')
    version, mark = detect(rom, manifest, check, progress)
    if wanted not in (None, version):
        raise Problem('update_other', label=LABELS[wanted])
    result = manifest['versoes'][version]['resultado']
    if disk_usage(stage.parent).free < result['bytes'] + 64 * BLOCK:
        raise Problem('no_space', size=150)
    stage.mkdir()
    game = stage / game_name(version)
    with rom.open('rb') as source, game.open('x+b') as output:
        if stamp(fstat(source.fileno())) != mark:
            raise Problem('bad_moved')
        emit('step_apply')
        try:
            digest = apply(deltas[version], source, output, check, lambda done: progress(done, result['bytes']))
        except Problem:
            raise
        except ValueError as exc:                              # patch.py explica o defeito do patch; para a pessoa, o remédio é um só
            raise Problem('damaged') from exc
        output.flush()
        fsync(output.fileno())                                 # no disco de verdade antes de tomar o lugar do jogo antigo
    if digest != result['sha256']:
        raise Problem('damaged')
    emit('step_game')
    check_game(game, result, check, progress)
    copyfile(folder / f'README.{language}.txt', stage / 'README.txt')
    copytree(folder / 'licencas', stage / 'licenses')
    check()
    return version


def build_game(folder, rom, destination, manifest, deltas, language, emit, progress, check):
    """Gera destination com o jogo e devolve a versão. Nada aparece no destino antes de o resultado ser relido e conferido."""
    if destination.exists():
        raise Problem('folder_exists')
    if not destination.parent.is_dir():
        raise Problem('folder_parent')
    with windows.scratch_folder(destination.parent, '.mm2r-') as scratch:
        stage = Path(scratch) / 'resultado'
        version = make_stage(folder, rom, stage, manifest, deltas, language, emit, progress, check)
        if destination.exists():
            raise Problem('folder_exists')
        stage.rename(destination)
    return version


def check_closed(destination):
    """O Windows não deixa abrir para escrita um programa em uso: é assim que se sabe se o emulador desta pasta está aberto."""
    executable = destination / 'melonDS' / melonds.EXE
    if executable.is_file() and executable.stat().st_mode & S_IWRITE:    # somente leitura: não dá para saber, e o aviso na tela já pede para fechar
        try:
            executable.open('r+b').close()
        except PermissionError as exc:
            raise Problem('emulator_open') from exc


def swap(new, old):
    """Põe new no lugar de old de uma vez, mesmo que old esteja marcado como somente leitura."""
    if old.exists():
        old.chmod(S_IREAD | S_IWRITE)
    replace(new, old)


def back_up(save, scratch):
    """Cópia conferida do save, ao lado dele, com a data no nome. Nunca passa por cima de outra cópia."""
    if not save.is_file():
        return None
    data = save.read_bytes()
    draft = scratch / 'save'
    with draft.open('xb') as output:
        output.write(data)
        output.flush()
        fsync(output.fileno())
    if draft.read_bytes() != data:
        raise Problem('save_copy')
    target = save.with_name(f'{save.stem} (backup {strftime("%Y-%m-%d %H-%M-%S")}).sav')
    draft.rename(target)                                       # no Windows, rename recusa se o nome já existir
    return target


def update(folder, rom, destination, *, language='en', emit=noop, progress=noop, cancelled=lambda: False, expected=MANIFEST_SHA256):
    """Troca o jogo de uma versão anterior pelo desta. Devolve (jogo, emulador ou None, cópia do save ou None).
    Save, emulador, configurações e atalho não são tocados. O jogo antigo só sai, de uma vez, quando o novo está pronto e conferido."""
    def check():
        if cancelled():
            raise Cancelled

    destination = destination.resolve()
    check()
    emit('step_package')
    manifest, deltas = read_package(folder, expected)
    found, version = inspect(destination, manifest, check, progress), installed(destination)
    if version is None or found in (None, CURRENT, UNKNOWN, UNREADABLE):
        raise Problem('busy_game' if found == UNREADABLE else 'other_game')
    check_closed(destination)
    game = destination / game_name(version)
    with windows.scratch_folder(destination, '.mm2r-') as scratch:
        stage = Path(scratch) / 'resultado'
        make_stage(folder, rom, stage, manifest, deltas, language, emit, progress, check, version)
        emit('step_swap')
        check_closed(destination)
        backup = back_up(game.with_suffix('.sav'), Path(scratch))
        (destination / 'licenses').mkdir(exist_ok=True)
        for file in (stage / 'licenses').iterdir():
            swap(file, destination / 'licenses' / file.name)
        swap(stage / 'README.txt', destination / 'README.txt')
        swap(stage / game.name, game)                          # por último: é a troca que vale
    executable = destination / 'melonDS' / melonds.EXE
    return game, executable if executable.is_file() else None, backup


def install(folder, rom, destination, *, full=False, resume=False, desktop=None, language='en', emit=noop, progress=noop,
            cancelled=lambda: False, expected=MANIFEST_SHA256):
    """Devolve (jogo, emulador, atalho). full: também baixa o melonDS e cria o atalho. resume: o jogo já está na pasta."""
    def check():
        if cancelled():
            raise Cancelled

    destination = destination.resolve()
    check()
    emit('step_package')
    manifest, deltas = read_package(folder, expected)
    if resume:
        version = installed(destination)
        if version is None:
            raise Problem('other_game')
        emit('step_game')
        check_game(destination / game_name(version), manifest['versoes'][version]['resultado'], check, progress)
    else:
        version = build_game(folder, rom, destination, manifest, deltas, language, emit, progress, check)
    game = destination / game_name(version)
    if not full:
        return game, None, None
    check()
    emulator = destination / 'melonDS'
    executable = emulator / melonds.EXE
    if not emulator.exists():
        if disk_usage(destination).free < 128 * BLOCK:
            raise Problem('no_space', size=128)
        melonds.fetch_portable(emulator, check, progress, emit)
    elif not executable.is_file():
        raise Problem('emulator_folder')
    check()
    emit('step_shortcut')
    icon = destination / ICON
    if not icon.is_file():
        copyfile(ASSETS / 'jogo.ico', icon)
    shortcut = windows.write_shortcut(desktop or windows.desktop_path(), executable, game, icon, folder_name(version), say(language, 'shortcut_text'))
    return game, executable, shortcut
