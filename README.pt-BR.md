# powermate-driver

[English](README.md) · **Português**

Driver para o botão **Griffin PowerMate USB** (VID `077D`, PID `0410`) no **Windows, macOS e Linux**.
O software oficial da Griffin não funciona mais nos sistemas atuais. Este projeto faz o botão funcionar de novo.

## Gestos

| Gesto | Ação padrão |
|---|---|
| Girar para a direita | Volume + |
| Girar para a esquerda | Volume − |
| Clique | Mudo |
| Duplo clique | Próxima faixa |
| Segurar | Play / pause |

Dá para trocar a ação de cada gesto (veja [Configuração](#configuração)).

## Pacotes prontos

Baixe em [Releases](https://github.com/shmupsbr/powermate-driver/releases). Não precisa de Python:

| Sistema | Arquivo | Como instalar |
|---|---|---|
| Windows | `*-windows-x64-setup.exe` | Rode o instalador |
| Windows (portátil) | `*-windows-x64-portable.zip` | Descompacte e rode `powermate-driver.exe` |
| macOS Apple Silicon (M1–M4) | `*-macos-arm64.zip` | Descompacte, botão direito em `install.command` → Abrir |
| macOS Intel | `*-macos-intel.zip` | Descompacte, botão direito em `install.command` → Abrir |
| Linux x64 | `*-linux-x64.tar.gz` | Extraia e rode `./install.sh` |
| Linux ARM64 (Raspberry Pi) | `*-linux-arm64.tar.gz` | Extraia e rode `./install.sh` |

Os pacotes não têm assinatura digital, então o Windows (SmartScreen) e o macOS (Gatekeeper) podem avisar na primeira vez.

Os pacotes são gerados pelo GitHub Actions a cada tag `v*`. Para gerar localmente: `pip install pyinstaller .`, `python scripts/build.py`, `python scripts/package.py --version 1.0.0 --name <sistema>`.

## Instalar a partir do código


### Windows
1. Baixe ou clone este repositório.
2. Dê dois cliques em `install\windows\install.bat`.
   Ele instala o Python (via winget) se precisar, instala o driver e configura para iniciar com o Windows.

### macOS (Intel e Apple Silicon)
Funciona nos Macs Intel (`x86_64`) e Apple Silicon (`arm64`, M1/M2/M3/M4). O instalador detecta qual é o seu.

```bash
./install/macos/install.sh
```
Depois vá em **Ajustes do Sistema → Privacidade e Segurança** e permita o Python em **Monitoramento de Entrada** e **Acessibilidade**.

### Linux
```bash
./install/linux/install.sh
```
Ele instala uma regra udev (pede `sudo`), ativa o módulo `uinput` e liga um serviço de usuário do systemd.
Depois desconecte e reconecte o botão.

## Modo de teste

Mostra os gestos na tela em vez de executar as ações. Serve para ver se o botão está sendo detectado:

```bash
python -m powermate_driver --test
```
No Windows, você também pode dar dois cliques em `install\windows\test.bat`.

## Configuração

Crie o arquivo de configuração com os valores padrão:

```bash
python -m powermate_driver --init-config
```

O comando mostra onde o arquivo ficou:

| Sistema | Caminho |
|---|---|
| Windows | `%APPDATA%\powermate\config.json` |
| macOS | `~/Library/Application Support/powermate/config.json` |
| Linux | `~/.config/powermate/config.json` |

```json
{
  "actions": {
    "rotate_right": "volume_up",
    "rotate_left": "volume_down",
    "click": "mute",
    "double_click": "next",
    "hold": "play_pause"
  },
  "steps_per_tick": 1,
  "double_click_time": 0.30,
  "hold_time": 0.60
}
```

Ações disponíveis: `volume_up` (volume +), `volume_down` (volume −), `mute` (mudo), `play_pause`, `next` (próxima), `previous` (anterior), `stop` (parar), `none` (nada).

- `steps_per_tick`: quantos passos de volume para cada "clique" do giro.
- `double_click_time`: tempo máximo, em segundos, entre dois cliques para contar como duplo. O clique simples só dispara depois desse tempo.
- `hold_time`: quantos segundos segurando para contar como "segurar".

Depois de editar, reinicie o driver (saia e entre de novo na sua conta, ou reinicie o serviço).

## Como funciona

| | Entrada | Saída |
|---|---|---|
| Windows | hidapi | teclas de mídia via `keybd_event` |
| macOS | hidapi | teclas de mídia via `NSEvent` |
| Linux | evdev (módulo `powermate` do kernel) | teclado virtual uinput |

A detecção de gestos (`src/powermate_driver/gestures.py`) é a mesma nos três sistemas e tem testes:

```bash
python -m pytest tests
```

Detalhes técnicos: [docs/PROTOCOL.md](docs/PROTOCOL.md) (em inglês).

## Desinstalar

- Windows: `install\windows\uninstall.bat`
- macOS: `./install/macos/uninstall.sh`
- Linux: `./install/linux/uninstall.sh`

## Problemas comuns

- **"PowerMate not found"**: reconecte o botão, tente outra porta USB, rode o modo de teste.
- **Linux: permissão negada**: confira se a regra udev foi instalada e reconecte o botão.
- **macOS: nada acontece**: confira as permissões de Monitoramento de Entrada e Acessibilidade.
- A luz azul ainda não é controlada.

## Licença

MIT
