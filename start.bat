@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "node_modules\echarts\dist\echarts.min.js" (
  echo 正在安装依赖...
  call npm install
)
echo 正在启动本地服务器...
echo 请在浏览器打开: http://127.0.0.1:8080
echo 按 Ctrl+C 可停止服务
python -m http.server 8080
