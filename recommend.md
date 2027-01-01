# おすすめソフト
これらのアプリには様々な機能が備わっており、本ソフトで使用したモデルを流用できるものもあります(**WindowsとLinuxのみ可能**)。Webで見ている方はは右上のOutline(三本線)から全体を確認できます。
> [!IMPORTANT]
> WindowsとWebはWindows11、LinuxはWSL上のUbuntu26.04、Androidは[WSAWithGApps](https://github.com/yutajp2026/WSAWithGApps)で検証済み  
> Macは未検証

# アプリあり
## [InvokeAI](https://invoke.ai/start-here/installation/)(Windows/Linux/Mac)
最も使いやすく、本ソフトとのモデルの共有もしやすいです。
### 本ソフトからのモデル流用
1. モデルの検索欄に本ソフトのmodelsディレクトリへのパスを入力
2. スキャン
3. `Install in place`にチェックをつけてインストール
## [ComfyUI](https://comfy.org/download)(Windows/Linux/Mac) 
アプリ版ですが、ワークフローなどの知識が必要です。
### 本ソフトからのモデル流用
モデルフォルダーを変更(本ソフトv1.1~)
# ワンクリックインストール
## [SwarmUI](https://swarmui.net/)(Windows/Linux/Mac)
ワンクリックインストールなうえWindowsはデスクトップから起動できるので使いやすいです。
### インストール・起動時の注意点
- ワンクリックインストーラは**インストールしたい場所**に置きます。
- WindowsでGUIとして動作させたい場合は[.NET SDK 10.0](https://dotnet.microsoft.com/ja-jp/download/dotnet/10.0)が必要です。Linuxでは**GUI起動できません**。
- Web版は現在**WebUIにアクセスできません**。
- Linuxではインストール前にGitと特定のバージョンのPythonが必要です。下記コマンドでインストールしてください。
```bash
# Debian系(Ubuntuなど)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip git
```
```bash
# Arch系
sudo pacman -S git
sudo pacman -S yay
yay -S python312
```
### 本ソフトからのモデル流用
モデルフォルダーを変更(本ソフトv1.1~)
## [SD.Next](https://vladmandic.github.io/sdnext-docs/)(Windows/Linux)
Windowsのみランチャー版があります。
### インストール時の注意点
- Windowsランチャーのダウンロードと初回起動でセキュリティに引っ掛かります。
- Windowsランチャーでインストールするディレクトリは初期値がランチャーの場所になっていますが、オプションで編集できます。
- Linuxの場合は以下を実行した後に、`PYTHON="python3.13" bash webui.sh`で初回は起動してください。2回目以降はPYTHONの指定は必要ありません。
```bash
# Debian系(Ubuntuなど)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.13 python3.13-venv python3-pip
```
```bash
# Arch系
sudo pacman -S git
sudo pacman -S yay
yay -S python313
```
### 本ソフトからのモデル流用
Models内のStable-Diffusionに移動またはコピー
# コードのみ
## [stable-diffusion-webui](https://github.com/AUTOMATIC1111/stable-diffusion-webui)(Windows/Linux/Mac)
アプリの容量が比較的小さく(本ソフトよりは大きい)、WebUIは使いやすいです。しかし公式の説明通りにインストールしようとすると必ず詰むので独自にインストール方法を説明します。
### Windowsへのインストール
1. [Python3.10.6](https://www.python.org/downloads/release/python-3106/)をインストール(ほかのバージョンがある場合は環境変数にパスを追加しないことをおすすめします)
2. [VC Redist](https://learn.microsoft.com/ja-jp/cpp/windows/latest-supported-vc-redist?view=msvc-170)がない場合はインストール(torchが使います)
3. コマンドプロンプトを開き`winget install --id Git.Git -e --source winget`コマンドでgitをインストール
4. `git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git`コマンドでリポジトリをクローン
5. `webui-user.bat`の内容をメモ帳で下記に変更(下記PYTHONの値はPythonインストーラでの初期パスです。他のバージョンのPythonを使わないようにするために記載しています。必要に応じて変更または削除して構いません。)  
```
@echo off
set PYTHON="C:\Users\%username%\AppData\Local\Programs\Python\Python310\python.exe"

nvidia-smi
if not %errorlevel% == 0 (
    set "COMMANDLINE_ARGS=--use-cpu all --precision full --no-half --skip-torch-cuda-test"
) else (
    set COMMANDLINE_ARGS=
)

set STABLE_DIFFUSION_REPO=https://github.com/w-e-w/stablediffusion.git
set CLIP_PACKAGE=git+https://github.com/openai/CLIP.git

call webui.bat
```
6. `webui-user.bat`(起動ファイル)を実行
### Linuxへのインストール
1. 下記コマンドで依存関係をインストール
```bash
# Debian系(Ubuntuなど)
sudo apt install wget python3-pip git libgl1 libglib2.0-0
```
```bash
# Arch系
sudo pacman -S wget git
```
2. 下記コマンドでPython3.11.16をインストール
```bash
# Debian系(Ubuntuなど)
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.11 python3.11-venv
```
```bash
# Arch系
sudo pacman -S yay
yay -S python311
```
ℹ️Linuxの手順1, 2はMacの手順1, 2に代用可能(ただしPythonのバージョンに注意)  
3. `git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git`コマンドでリポジトリをクローン  
4. `webui-user.sh`の内容を下記に変更  
```bash
#!/bin/bash

python_cmd="python3.11"

if command -v nvidia-smi; then
    export COMMANDLINE_ARGS=
else
    export COMMANDLINE_ARGS="--use-cpu all --precision full --no-half --skip-torch-cuda-test"
fi

export STABLE_DIFFUSION_REPO=https://github.com/w-e-w/stablediffusion.git
export CLIP_PACKAGE=git+https://github.com/openai/CLIP.git

mkdir -p ~/sdwebui_cache
export TMPDIR=~/sdwebui_cache

```
5. `webui.sh`(起動ファイル)を実行  
### Macへのインストール
1. Homebrewがインストールされていない場合は、https://brew.sh/ja/ の手順に従ってインストールしてください。ターミナルウィンドウを開いたまま、「Next Steps」の指示に従ってHomebrewをPATHに追加してください。
2. 新しいターミナルウィンドウを開き、実行します`brew install cmake protobuf rust python@3.10 git wget`
3. Web UI リポジトリをクローンする:`git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui`
4. 使用したいStable Diffusionモデル/チェックポイントを`stable-diffusion-webui/models/Stable-diffusion` に配置します。もしお持ちでない場合は、[Stable Diffusion Modelsのダウンロード](https://github.com/AUTOMATIC1111/stable-diffusion-webui/wiki/Installation-on-Apple-Silicon#downloading-stable-diffusion-models)を参照してください。
5. `cd stable-diffusion-webui`で移動
6. `webui-user.sh`の内容を下記に変更
```bash
#!/bin/bash
python_cmd="python3.10"
export STABLE_DIFFUSION_REPO=https://github.com/w-e-w/stablediffusion.git
export CLIP_PACKAGE=git+https://github.com/openai/CLIP.git
```
7. そしてウェブUIを実行する`./webui.sh`。Python仮想環境がvenvを使って作成・有効化され、残っている依存関係は自動的にダウンロード・インストールされます。
8. 後で Web UI プロセスを再起動するには、もう一度`./webui.sh`実行してください。ウェブUIは自動更新されないことに注意してください。更新するには、`./webui.sh`を実行する前に`git pull`実行してください。

ℹ️Web版は現在**セットアップがうまくいきません**。
### 本ソフトからのモデル流用
`COMMANDLINE_ARGS`に`--models-dir '[本ソフトのmodelsディレクトリのパス]'`を追加(本ソフトv1.1~)  
⚠️ただし上記webui-user.bat/shではNvidia GPUが使えるか使えないかで追加する場所が違うので注意(使える場合は`COMMANDLINE_ARGS=`に、使えない場合は`COMMANDLINE_ARGS=--use-cpu all --precision full --no-half --skip-torch-cuda-test`に追加)
## [FastSDCPU](https://github.com/rupeshs/fastsdcpu)(Windows/Linux/Mac/Android/Web)
CPUだけで速く画像を生成でき、起動方法がさまざまです。おすすめはWindowsはGUI、LinuxはWebUIです。
### インストール・起動時の注意点
- Pythonと[UV](https://docs.astral.sh/uv/)が必要です。
- MCPサーバーの起動は現在できません。
- LinuxはGUI起動できません。
- Android版はガイド通りにインストールしようとすると詰むので以下に説明します。
### Androidへのインストール
1. termuxをインストール: [ストアから](https://play.google.com/store/apps/details?id=com.termux) or [F-droidから(**公式の推奨**だがどちらもあまり変わらん)](https://f-droid.org/packages/com.termux/)
2. termuxで以下を実行してPRootをインストール  
```
pkg update
pkg upgrade -y
termux-setup-storage
pkg install wget git proot python-pip proot-distro -y
```
3. `pip install antlr4-python3-runtime==4.9.3 --break-system-packages`でantlr4をインストール  
4. 以下を実行して**Ubuntu22.04**(**バージョン重要**)をインストールしてログイン  
```
proot-distro install ubuntu:22.04 --name ubuntu
proot-distro login ubuntu
```
5. Ubuntu上で以下を実行(**Pythonのバージョンも重要**)  
```bash
apt update && apt upgrade -y && apt-get install curl git gcc make build-essential python3.11 python3.11-dev python3-distutils python3-pip python3.11-venv libgl1 libglib2.0-0 libsm6 libxrender1 libxext6 -y
wget -qO- https://astral.sh/uv/install.sh | sh
```
6. `logout`を実行  
7. 再度ログイン`proot-distro login ubuntu`  
8. `git clone https://github.com/rupeshs/fastsdcpu`を実行してFastSDCPUをクローン  
9. `cd fastsdcpu`で移動
10. 以下を実行してインストール  
```bash
chmod +x install.sh
export UV_LINK_MODE=copy
export UV_CACHE_DIR=/env/cache/uv
./install.sh --disable-gui
```
11. `./start-webui.sh`で起動
12. ブラウザで http://127.0.0.1:7860/ を開く  
ℹ️2回目以降は手順7(4のスクリプト2行目も同じ)、9、11、12を順に実行してください。

### 本ソフトからのモデル流用
1. configs\stable-diffusion-models.txtにパスを入力
2. GUI/WebUIを起動
3. LCM-Loraを有効化/選択
4. LCM-Loraベースモデルを変更
