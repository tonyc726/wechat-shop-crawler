# 创建并发送礼物

> https://developers.weixin.qq.com/miniprogram/dev/platform-capabilities/business-capabilities/cooperation_shop/create_present_order.html

**文档路径**: 连接小店 > 小程序连接小店 > 小程序服务端接口 > 合作商家为小程序发放礼物 > 创建并发送礼物

---

微信开放文档

- [指南](/miniprogram/dev/framework/)
- [框架](/miniprogram/dev/reference/)
- [组件](/miniprogram/dev/component/)
- [API](/miniprogram/dev/api/)
- [服务端](/miniprogram/dev/OpenApiDoc/)
- 平台能力 · 商业能力
  - [行业能力](/miniprogram/dev/platform-capabilities/industry/)
  - [商业能力](/miniprogram/dev/platform-capabilities/business-capabilities/)
  - [多端能力](/miniprogram/dev/platform-capabilities/miniapp/intro/intro)
  - [服务市场](/miniprogram/dev/platform-capabilities/service-market/)
  - [城市服务](/miniprogram/dev/platform-capabilities/cityservice/)
  - [付费能力](/miniprogram/dev/platform-capabilities/charge/)
  - [拓展能力](/miniprogram/dev/platform-capabilities/extended/)

- [工具](/miniprogram/dev/devtools/devtools)
- 云服务
  - [云开发](/miniprogram/dev/wxcloudservice/wxcloud/basis/getting-started)
  - [云托管](/miniprogram/dev/wxcloudservice/wxcloudrun/src/)

- [更新日志](/miniprogram/dev/framework/release/)

[开发](javascript:;)

- ![](https://res.wx.qq.com/t/components/icons/base/translate_regular.svg)

中文

EN

取消

- [平台能力](javascript:;)

## [#](#创建并发送礼物) 创建并发送礼物

通过该接口创建并发送小店授权送礼商品给指定用户

### [#](#接口调用请求说明) 接口调用请求说明

```language-text
http请求方式: POST
https://api.weixin.qq.com/channels/ec/order/presentorder/create?access\_token=ACCESS\_TOKEN
```

### [#](#请求参数说明) 请求参数说明

| 参数名      | 类型   | 是否必填 | 描述                        |
| ----------- | ------ | -------- | --------------------------- |
| activity_id | string | 是       | 活动id                      |
| openid      | string | 是       | 用户openid                  |
| shop_appid  | string | 是       | 合作小店appid               |
| wishmessage | string | 是       | 礼物祝福语信息，最大100字符 |
| product_id  | string | 是       | 指定活动商品                |
| sku_id      | string | 是       | 指定活动sku                 |

### [#](#请求示例) 请求示例

```language-json
{
"activity\_id": "22123",
"openid": "oDiTs6x9ccP19TfQH5OvKOWeXAeo",
"shop\_appid": "wxxxxxxxxxxxxxxxxx",
"wishmessage": "祝福你",
"product\_id": "10000239729501",
"sku\_id": "3623160014"
}
```

### [#](#返回参数说明) 返回参数说明

| 参数名           | 类型   | 是否必填 | 描述     |
| ---------------- | ------ | -------- | -------- |
| errcode          | number | 是       | 错误码   |
| errmsg           | string | 是       | 错误信息 |
| present_order_id | string | 是       | 礼物单id |

### [#](#返回示例) 返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"present\_order\_id": "4226341196275658752"
}
```

### [#](#错误码) 错误码

| 错误码     | 描述                     | 说明                                 |
| ---------- | ------------------------ | ------------------------------------ |
| 0          | 成功                     |                                      |
| 40097      | 参数错误                 | 请求参数不符合规范                   |
| 108002     | 商品状态异常             | 下架/非正常在售/被治理不可购买       |
| 608016     | 该商品不在礼物池         | 商品未加入活动送礼池                 |
| 608010     | 平台风控校验未通过       | 触发平台风控规则                     |
| 608021     | 商品送礼价格过高         | 超过2万元限制                        |
| 6080060    | 送礼份数超出预设活动库存 | 超出活动库存限制                     |
| 6080061    | 送礼商品非预设活动商品   | 商品与活动配置不匹配                 |
| 其他错误码 | 详见通用错误码           | 基础系统错误/接口调用失败/权限问题等 |

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 复制
- 问题反馈

[反馈](javascript:;)
