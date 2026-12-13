#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
export PATH="$ROOT/.local/bin:$PATH"

usage() {
  cat <<'EOF'
喂鱼 AI 剪辑统一入口

用法：
  ./weiyu.sh setup                         初始化本地依赖
  ./weiyu.sh status                        检查环境和渲染助手
  ./weiyu.sh new behind <片名>              创建人后大字工程
  ./weiyu.sh new pip <片名> "标题|副标题|英文" 创建圆窗关系图工程
  ./weiyu.sh ingest <视频> <工程目录>       转写并生成气口剪辑输入
  ./weiyu.sh gate <工程目录> <阶段>         运行 plan/cut/preview/package/export 闸门
  ./weiyu.sh studio <工程目录>              启动 Remotion Studio
  ./weiyu.sh report <工程目录>              输出最终验收报告

导出、确认文件、审片轮次仍按 AGENTS.md 的闸门顺序执行。
EOF
}

cmd=${1:-help}
shift || true
case "$cmd" in
  setup) exec ./setup.sh "$@" ;;
  status)
    ./setup.sh || true
    exec python3 tools/render_request.py status
    ;;
  new)
    style=${1:?请指定 behind 或 pip}
    name=${2:?请指定片名}
    case "$style" in
      behind) exec skills/behind-word-viz/scripts/new_project.sh "projects/${name}-behind" ;;
      pip)
        title=${3:?pip 需要标题参数，例如 "第一行|第二行|english"}
        exec skills/pip-board-viz/scripts/new_project.sh "projects/${name}-pip" --cut-first --title "$title"
        ;;
      *) echo "未知风格：$style" >&2; exit 2 ;;
    esac
    ;;
  ingest)
    video=${1:?请指定视频路径}
    project=${2:?请指定工程目录}
    exec python3 skills/remotion-cut/scripts/rc_ingest.py "$video" "$project"
    ;;
  gate)
    project=${1:?请指定工程目录}
    stage=${2:?请指定阶段}
    exec python3 tools/gate.py "$project" "$stage"
    ;;
  studio)
    project=${1:?请指定工程目录}
    exec python3 tools/render_request.py studio-start "$project"
    ;;
  report)
    project=${1:?请指定工程目录}
    exec python3 tools/gate.py report "$project"
    ;;
  help|-h|--help) usage ;;
  *) echo "未知命令：$cmd" >&2; usage >&2; exit 2 ;;
esac
