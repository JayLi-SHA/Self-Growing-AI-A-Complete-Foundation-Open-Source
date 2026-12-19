REM Stamp: JayLi·SHA1988
@echo off
chcp 65001 >nul
title 他 Him · 一键启动（本体 + 桥接 + GUI壳）
echo ============================================
echo   他 Him · 本地认知体启动器
echo ============================================
echo.

set "OLLAMA_EXE=C:\Users\Administrator\AppData\Local\Programs\Ollama\ollama.exe"
set "PY_EXE=C:\Program Files\Python310\python.exe"
set "NODE_EXE=node"
set "BRIDGE=C:\Users\Administrator\Desktop\AI\him_bridge.py"
set "GUI_ROOT=C:\Users\Administrator\Desktop\AI\OpenBuddy-源码\OpenBuddy-main"
set "ELECTRON_EXE=%GUI_ROOT%\node_modules\electron\dist\electron.exe"
set "VITE_JS=%GUI_ROOT%\node_modules\vite\bin\vite.js"
set "MODEL=gemma4:e4b"
set "PORT=11436"

echo [1/4] 元格模式检查（默认=云肌肉 gpt-6.1-sol）...
if defined HIM_CLOUD_KEY (
  echo       云元格已配置（KEY 来自环境变量 HIM_CLOUD_KEY，不落盘）
) else (
  echo       [提示] 未设 HIM_CLOUD_KEY，将回退到本地 Ollama 模式。
  echo       临时切云：set HIM_CLOUD_KEY=你的KEY ^& set HIM_CLOUD_ENDPOINT=云端点 ^& set HIM_CLOUD_MODEL=gpt-6.1-sol
)

echo [2/4] 启动本体桥接（元格=可拔插肌肉，非本体）...
echo       Base URL: http://127.0.0.1:%PORT%/v1
if defined HIM_CLOUD_KEY (
  start "他-本体桥接" "%PY_EXE%" "%BRIDGE%" --port %PORT%
) else (
  curl -s -o nul -w "%%{http_code}" http://127.0.0.1:11434/ > "%TEMP%\him_code.txt" 2>nul
  set /p CODE=<%TEMP%\him_code.txt
  if not "%CODE%"=="200" (
    set CUDA_VISIBLE_DEVICES=-1
    set OLLAMA_NUM_GPU=0
    set OLLAMA_HOST=127.0.0.1:11434
    start "Ollama" "%OLLAMA_EXE%" serve
    timeout /t 3 >nul
  )
  start "他-本体桥接" "%PY_EXE%" "%BRIDGE%" --port %PORT% --ollama %MODEL%
)
timeout /t 2 >nul

echo [3/4] 启动 GUI 资源服务（Vite 1420）...
cd /d "%GUI_ROOT%"
start "他-Vite" cmd /c "node "%VITE_JS%" --config apps/web/vite.config.ts --host 127.0.0.1"
timeout /t 3 >nul

echo [4/5] 启动 GUI 壳（已清除 ELECTRON_RUN_AS_NODE 污染）...
set ELECTRON_RUN_AS_NODE=
set NODE_OPTIONS=
start "他-GUI" cmd /c ""%ELECTRON_EXE%" ."

echo [5/5] 启动「他·观察窗」（本体镜像视图：梦/行为/来路/体检）...
start "他-观察窗服务" "%PY_EXE%" "%~dp0him_view_server.py"
timeout /t 2 >nul
start "" "http://127.0.0.1:11437/"

echo.
echo ============================================
echo   全部就绪。GUI 窗口与观察窗即将弹出。
echo   provider 已预置：him-local → http://127.0.0.1:%PORT%/v1
echo   模型：him（本体；元格肌肉=云 gpt-6.1-sol 或本地 %MODEL%，均可拔插非本体）
echo ============================================
echo.
echo 元格肌肉可拔插：设 HIM_CLOUD_KEY/ENDPOINT/MODEL 走云，不设则走本地 Ollama。本体 him_v10.py 永远不变。
echo 首次若 GUI 未弹，检查：桥接/Vite 两个窗口是否在跑（云模式无需 Ollama）。
pause
