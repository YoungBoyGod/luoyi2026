# Bazel 宏定义文件
# 集中管理构建配置，减少重复

load("@rules_cc//cc:defs.bzl", _cc_binary = "cc_binary", _cc_library = "cc_library")

# 获取构建类型的宏定义
def get_build_defines():
    """返回根据构建类型的宏定义"""
    return select({
        "//:release": ["PRODUCT_RELEASE"],
        "//:debug": ["PRODUCT_DEBUG"],
        # 未来添加新类型只需在这里添加一行
        # "//:staging": ["PRODUCT_STAGING"],
        "//conditions:default": [],
    })

# 获取编译选项
def get_build_copts():
    """返回根据构建类型的编译选项"""
    return select({
        "//:release": ["-O2"],
        "//:debug": ["-g", "-O0"],
        "//conditions:default": ["-O1"],
    })

# 简化的 cc_library，不需要模块特定的宏
def cc_library_with_config(name, **kwargs):
    """
    自定义 cc_library，使用统一的构建配置

    Args:
        name: 库名称
        **kwargs: 其他 cc_library 参数
    """
    _cc_library(
        name = name,
        **kwargs
    )

# 自定义 cc_binary，自动应用配置
def cc_binary_with_config(name, **kwargs):
    """
    自定义 cc_binary，自动根据构建类型添加宏和编译选项

    Args:
        name: 可执行文件名称
        **kwargs: 其他 cc_binary 参数
    """
    defines = kwargs.pop("defines", [])
    copts = kwargs.pop("copts", [])

    # 自动添加构建类型宏
    defines = defines + get_build_defines()

    # 自动添加编译选项
    copts = copts + ["-Wall", "-std=c11"] + get_build_copts()

    _cc_binary(
        name = name,
        defines = defines,
        copts = copts,
        **kwargs
    )
