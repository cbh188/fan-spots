echo "🔍 深度网络诊断..."

echo "1. 检查系统网络接口..."
ip addr show

echo "2. 检查路由表..."
ip route

echo "3. 测试到各大镜像站的连接..."
mirrors=(
  "docker.m.daocloud.io"
  "dockerproxy.com" 
  "mirror.baidubce.com"
  "hub-mirror.c.163.com"
  "docker.rainbond.cc"
  "registry-1.docker.io"
)

for mirror in "${mirrors[@]}"; do
  echo "测试 $mirror ..."
  if timeout 10 curl -I "https://$mirror" &>/dev/null; then
    echo "  ✅ 可访问"
  else
    echo "  ❌ 不可访问"
  fi
done

echo "4. 检查防火墙状态..."
sudo ufw status

echo "5. 检查Docker网络..."
sudo docker network ls

echo "6. 测试基础网络工具..."
which curl
which wget
which ping

echo "✅ 深度诊断完成"
