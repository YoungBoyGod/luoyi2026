# 定义工作空间名称
workspace(name = "cdemo")

# 加载 HTTP 下载工具，用于获取外部依赖
load("@bazel_tools//tools/build_defs/repo:http.bzl", "http_archive")

# 下载并配置 C/C++ 规则集
# Bazel 7.0+ 版本需要显式加载 rules_cc
http_archive(
    name = "rules_cc",
    urls = ["https://github.com/bazelbuild/rules_cc/releases/download/0.0.9/rules_cc-0.0.9.tar.gz"],
    sha256 = "2037875b9a4456dce4a79d112a8ae885bbc4aad968e6587dca6e64f3a0900cdf",
)

