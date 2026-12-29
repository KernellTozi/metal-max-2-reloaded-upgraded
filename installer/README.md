# Metal Max 2 Reloaded Upgraded — instalador

Código do instalador do mod para Windows x64. Kernell Tozi, 2026. GPL-3.0-only (`LICENSE`); outras licenças em `licencas/`.

- `upgraded_installer/textos.py`: todos os textos, em inglês, japonês e português. O resto do programa só usa as chaves.
- `gui.py`: janela e bandeiras. `core.py`: reconhece a ROM por tamanho e SHA-256, aplica o patch dela e confere o resultado.
- `patch.py`: leitor de BPS. `melonds.py`: baixa o melonDS oficial. `windows.py`: atalho. `pacote.py`: SHA-256 do único pacote aceito.
- `gerar_bandeiras.py` e `gerar_icone.py`: desenhos da janela. `leia-me/`: o texto que acompanha o jogo, no idioma escolhido.

São aceitas três ROMs: a japonesa original, a inglesa (Metal Dreamers v1.0) e a da nossa tradução PT-BR (v1.0.0). Cada uma tem o seu patch.

## Compilar

Windows x64 e Python 3.13 com Tcl/Tk. A pasta `pacote/` precisa ter `manifesto.json`, os três `.bps` da mesma versão, os três `README.*.txt` e
`licencas/`. Na versão publicada do código só faltam os `.bps`, que são distribuídos ao lado.

```powershell
python -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --require-hashes --only-binary :all: -r requirements-build.txt
& .\.venv\Scripts\python.exe -m unittest discover -s tests
.\compilar.ps1
```

Para abrir sem compilar: `python main.py --pacotes pacote`.
