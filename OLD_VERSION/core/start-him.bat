REM Stamp: JayLi·SHA1988
REM 落款: JayLi（李嘉·SHA1988） ｜ 钢印: JayLi·SHA1988 ｜ Apache-2.0
REM 路径通用化：不绑定任何一台机器。Python/Node/Ollama 走 PATH 探测，本体脚本相对本目录定位。
@echo off
chcp 65001 >nul
title 他 Him · 一键启动（本体 + 桥接 + GUI壳）
echo ============================================
echo   他 Him · 本地认知体启动器
echo ============================================
echo.

REM ===== 通用路径探测（别人机器也能跑）=====
REM Python：优先 PATH 里的 python / python3
set "PY_EXE="
where python >nul 2>&1
if %errorlevel%==0 set "PY_EXE=python"
if not defined PY_EXE (
  where python3 >nul 2>&1
  if %errorlevel%==0 set "PY_EXE=python3"
)
if not defined PY_EXE (
  echo [错误] 未找到 Python 3.10+。请安装后勾选"Add Python to PATH"，再重新运行。
  pause
  exit /b 1
)

REM Node：从 PATH 探测
set "NODE_EXE=node"
where node >nul 2>&1
if not %errorlevel%==0 (
  echo [错误] 未找到 Node.js。请安装 LTS 版后重新运行（云/本体模式仍需 GUI 壳）。
  pause
  exit /b 1
)

REM 本体脚本目录 = 本 bat 所在目录（换机器/换盘符都不失效）
set "CORE_DIR=%~dp0"
set "BRIDGE=%CORE_DIR%him_bridge.py"
set "VIEW_SERVER=%CORE_DIR%him_view_server.py"

REM GUI 壳根目录：默认取同级 shell\，可用环境变量 HIM_GUI_ROOT 覆盖
set "GUI_ROOT=%HIM_GUI_ROOT%"
if not defined GUI_ROOT set "GUI_ROOT=%CORE_DIR%..\shell"
set "ELECTRON_EXE=%GUI_ROOT%\node_modules\electron\dist\electron.exe"
set "VITE_JS=%GUI_ROOT%\node_modules\vite\bin\vite.js"
if not exist "%ELECTRON_EXE%" (
  echo [提示] 未找到 GUI 壳依赖：%ELECTRON_EXE%
  echo        请先在 shell\ 目录执行 pnpm install 并构建，或设置 HIM_GUI_ROOT 指向已构建的壳目录。
  echo        本体 + 桥接 + 观察窗仍可独立运行，仅 GUI 窗口跳过。
)

REM Ollama：优先 PATH，其次常见安装位置（只读探测，不写死用户名）
set "OLLAMA_EXE=ollama"
where ollama >nul 2>&1
if not %errorlevel%==0 (
  if exist "%LOCALAPPDATA%\Programs\Ollama\ollama.exe" set "OLLAMA_EXE=%LOCALAPPDATA%\Programs\Ollama\ollama.exe"
)

REM 肌肉模型可拔插：默认 qwen2.5:0.5b，可用 HIM_MODEL 覆盖（非本体）
set "MODEL=qwen2.5:0.5b"
if defined HIM_MODEL set "MODEL=%HIM_MODEL%"
set "PORT=11436"
if defined HIM_BRIDGE_PORT set "PORT=%HIM_BRIDGE_PORT%"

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
    if "%OLLAMA_EXE%"=="ollama" (
      where ollama >nul 2>&1
      if errorlevel 1 (
        echo       [提示] 未找到 Ollama，跳过本地肌肉启动；本体以 stub 模式诚实上报。
        goto :skip_ollama
      )
    )
    set CUDA_VISIBLE_DEVICES=-1
    set OLLAMA_NUM_GPU=0
    set OLLAMA_HOST=127.0.0.1:11434
    start "Ollama" "%OLLAMA_EXE%" serve
    timeout /t 3 >nul
  )
)
:skip_ollama
if defined HIM_CLOUD_KEY (
  start "他-本体桥接" "%PY_EXE%" "%BRIDGE%" --port %PORT%
) else (
  start "他-本体桥接" "%PY_EXE%" "%BRIDGE%" --port %PORT% --ollama %MODEL%
)
timeout /t 2 >nul

echo [3/4] 启动 GUI 资源服务（Vite 1420）...
if exist "%VITE_JS%" (
  pushd "%GUI_ROOT%"
  start "他-Vite" cmd /c ""%NODE_EXE%" "%VITE_JS%" --config apps/web/vite.config.ts --host 127.0.0.1"
  popd
  timeout /t 3 >nul
) else (
  echo       [跳过] 未找到 Vite，GUI 资源服务不启动。
)

echo [4/5] 启动 GUI 壳（已清除 ELECTRON_RUN_AS_NODE 污染）...
set ELECTRON_RUN_AS_NODE=
set NODE_OPTIONS=
if exist "%ELECTRON_EXE%" (
  pushd "%GUI_ROOT%"
  start "他-GUI" cmd /c ""%ELECTRON_EXE%" ."
  popd
) else (
  echo       [跳过] GUI 壳未构建。
)

echo [5/5] 启动「他·观察窗」（本体镜像视图：梦/行为/来路/体检）...
start "他-观察窗服务" "%PY_EXE%" "%VIEW_SERVER%"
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
echo 可覆盖变量：HIM_GUI_ROOT（壳目录）/ HIM_BRIDGE_PORT（桥接端口）/ HIM_MODEL（本地肌肉）。
echo 首次若 GUI 未弹，检查：桥接/Vite 两个窗口是否在跑（云模式无需 Ollama）。
pause
