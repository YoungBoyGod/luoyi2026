#include <stdio.h>
#include "lib/io/io_demo.h"
#include "lib/file/file_demo.h"

int main() {
    printf("=== cdemo 应用程序 ===\n");

    // 显示顶层构建配置
    #ifdef PRODUCT_RELEASE
    printf("[主程序] 构建类型: RELEASE\n");
    #elif defined(PRODUCT_DEBUG)
    printf("[主程序] 构建类型: DEBUG\n");
    #else
    printf("[主程序] 构建类型: 默认\n");
    #endif

    printf("\n");

    // 输入输出演示
    char name[50];
    int age;

    printf("请输入你的名字: ");
    scanf("%s", name);

    printf("请输入你的年龄: ");
    scanf("%d", &age);

    printf("你好 %s，你今年 %d 岁\n", name, age);

    // 文件操作演示
    file_write_demo(name, age);
    file_read_demo();

    return 0;
}
