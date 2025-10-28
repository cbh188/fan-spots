MAX_RETRIES=3
RETRY_COUNT=0

echo "🚀 启动球迷聚点服务..."

while [ $RETRY_COUNT -lt $MAX_RETRIES ]; do
    echo "尝试启动服务... (第 $((RETRY_COUNT+1)) 次)"
    
    docker-compose up -d
    
    # 等待一段时间检查服务状态
    sleep 30
    
    # 检查服务是否正常启动
    if docker-compose ps | grep -q "Up"; then
        echo "✅ 服务启动成功！"
        docker-compose ps
        exit 0
    else
        echo "❌ 服务启动失败，准备重试..."
        docker-compose down
        RETRY_COUNT=$((RETRY_COUNT+1))
        sleep 10
    fi
done

echo "❌ 经过 $MAX_RETRIES 次重试后仍无法启动服务"
exit 1
