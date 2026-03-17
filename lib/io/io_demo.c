#include <stdio.h>
#include "io_demo.h"

void input_output_demo() {
    // 使用统一的构建配置宏
    #ifdef PRODUCT_RELEASE
    printf("[IO模块] Release 模式\n");
    #elif defined(PRODUCT_DEBUG)
    printf("[IO模块] Debug 模式 - 详细日志已启用\n");
    #else
    printf("[IO模块] 默认模式\n");
    #endif

    char name[50];
    int age;

    printf("请输入你的名字: ");
    scanf("%s", name);

    printf("请输入你的年龄: ");
    scanf("%d", &age);

    printf("你好 %s，你今年 %d 岁\n", name, age);
}
