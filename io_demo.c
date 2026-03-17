#include<stdio.h>
#include "demo.h"

void input_output_demo() {
    char name[50];
    int age;

    printf("请输入你的名字: ");
    scanf("%s", name);

    printf("请输入你的年龄: ");
    scanf("%d", &age);

    printf("你好 %s，你今年 %d 岁\n", name, age);

    file_write_demo(name, age);
}