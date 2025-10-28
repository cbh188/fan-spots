from fastapi import FastAPI
# from app.api.v1 import auth, venues, tags

class RouteRegistry:
    def __init__(self):
        self.routers = []
    
    def register_router(self, router, prefix: str = "", tags: list = None):
        """注册路由"""
        self.routers.append({
            "router": router,
            "prefix": prefix,
            "tags": tags or []
        })
    
    def setup_routes(self, app: FastAPI):
        """设置所有路由到FastAPI应用"""
        for route in self.routers:
            app.include_router(
                route["router"],
                prefix=route["prefix"],
                tags=route["tags"]
            )

# 创建全局路由注册器实例
route_registry = RouteRegistry()

# 注册所有路由
# route_registry.register_router(auth.router, prefix="/api/v1/auth", tags=["认证"])
# route_registry.register_router(venues.router, prefix="/api/v1/venues", tags=["观赛点"])
# route_registry.register_router(tags.router, prefix="/api/v1/tags", tags=["标签"])
