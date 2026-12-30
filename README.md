# Super SD Launcher
画像生成AIであるStable Diffusionを簡単に使えるようにしたアプリ。

# 特徴
- Web UI
  - Gradioを使ったWebUI(Windowsのみ自動でブラウザを開く)
  - ワンクリックで実行
- 生成
  - diffusersを使用
  - txt2imgとimg2img
  - 日本語プロンプト対応
  - デバイスを自動選択(CPU、Nvidia GPU)
  - DPMSolverMultistepScheduler使用
- モデル
  - Stable Diffusion 1.5を自動ダウンロード(v1.1より、sdwebui.exe/shと同じディレクトリに`model_settings.txt`を作成すると阻止できるようにしました。)
  - モデル変更(詳細は[モデルを探そう](https://github.com/yutajp2026/super-sd-launcher#モデルを探そう))

# インストール
## Windows
[**Releases**](https://github.com/yutajp2026/super-sd-launcher/releases)にインストーラを公開
> [!CAUTION]
> - ダウンロード時とインストール時にセキュリティに引っ掛かります。
> - アンインストール時、モデルなどは削除されません。手動で削除してください。

## Linux
1. 下記のコマンドでPythonとgitをインストール
```bash
# Debian系(Ubuntuなど)
sudo apt update
sudo apt install python3 python3-pip python3-venv git
```
```bash
# Red Hat系(Oracle Linuxなど)
sudo dnf install python3 python3-pip python3-venv git
```
```bash
# Arch系
sudo pacman install python3 python3-pip python3-venv git
```
```bash
# SUSE系
sudo zypper install python3 python3-pip python3-venv git
```
2. `git clone https://github.com/yutajp2026/sd-diffusers-jp.git`でこのリポジトリをクローン
3. `cd sd-diffusers-jp`でスクリプトディレクトリに移動
4. `bash sdwebui.sh`で実行 ⚠️linuxの場合は自動でブラウザを開きません。
5. `git pull`でアップデート

# ライセンス
本プロジェクトは、必要に応じて自由に改変・利用できます。ただし、悪用は厳禁です。

# Stable Diffusionに興味を持った方へ
### モデルを探そう
本ソフトは、様々なモデルに対応しており、safetensorsやckptを好きな場所にダウンロードして、モデル設定でファイルパスを入力するとモデルを変更できます。ただし、**SD1.xまたは2.x系チェックポイントのみ**対応しています。

以下リンクにはたくさんのDiffusion(拡散)モデルが載っています。
- https://civitai.com/models?sort=Highest+Rated&types=Checkpoint&baseModels=SD+1.4&baseModels=SD+1.5&baseModels=SD+1.5+LCM&baseModels=SD+1.5+Hyper&baseModels=SD+2.0&baseModels=SD+2.1
- https://huggingface.co/models?pipeline_tag=text-to-image&library=safetensors,diffusers&sort=trending&search=stable-diffusion

### おすすめソフト
[recommend.md](https://github.com/yutajp2026/sd-diffusers-jp/blob/main/recommend.md)に記載したアプリには、様々な機能が備わっています。本ソフトでダウンロードしたモデルを使う方法なども載せてあります。
