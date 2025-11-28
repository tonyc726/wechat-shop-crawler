# 订单下单

> https://developers.weixin.qq.com/doc/store/shop/notify/order_callback/channels_ec_order_new.html

**文档路径**: 事件通知 > 订单管理 > 订单下单

---

事件通知 / 订单管理 / 订单下单

- [微信小店](/doc/store/shop/)
- [联盟带货机构](/doc/store/leagueheadsupplier/)
- [带货助手](/doc/store/talent/)
- [供货商](/doc/store/supplier/)

[中文](javascript:;)

- ![](https://res.wx.qq.com/t/components/icons/base/translate_regular.svg)

中文

EN

取消

- [微信小店](javascript:;)

事件通知 /订单管理 /订单下单 /

# [#](#订单下单) 订单下单

### [#](#接口说明) 接口说明

微信小店会通过该接口将订单下单的消息通知给商户

相关 API 接口：

- [获取订单列表](../../API/channels-shop-order/api_getorderlist)
- [获取订单详情](../../API/channels-shop-order/api_getorder)

### [#](#注意事项) 注意事项

- 回调url设置和消息推送规则需参考[消息推送文档](../../dev_before/message_push) ，如果设置的回调url无法访问，商户将无法收微信小店发送的通知；

### [#](#重试规则) 重试规则

如果接收方未能响应http请求（最长等待5秒），会认为推送失败，并以一定策略重试推送。重试策略为0s/0s/10s/1min/5min/30min/60min/60min/60min，最多推送10次，总计约3.6h。

### [#](#请求参数说明) 请求参数说明

| 参数         | 类型             | 描述                                                                                                               |
| ------------ | ---------------- | ------------------------------------------------------------------------------------------------------------------ |
| ToUserName   | string           | 小店UserName                                                                                                       |
| FromUserName | string           | 订单用户的OpenID                                                                                                   |
| CreateTime   | number           | 事件时间，Unix时间戳，即格林威治时间1970年01月01日00时00分00秒(北京时间1970年01月01日08时00分00秒)起至现在的总秒数 |
| MsgType      | string           | 消息类型，固定为 event                                                                                             |
| Event        | string           | 事件类型，本接口固定为 channels_ec_order_new                                                                       |
| order_info   | object OrderInfo | 事件主体，结构体参数可参考OrderInfo结构体                                                                          |

### [#](#请求参数示例（解密后的明文JSON）) 请求参数示例（解密后的明文JSON）

```language-json
{
"ToUserName": "gh\_\*",
"FromUserName": "OPENID",
"CreateTime": 1662480000,
"MsgType": "event",
"Event": "channels\_ec\_order\_new",
"order\_info": {
"order\_id": 3705115058471208928
}
}
```

### [#](#返回参数说明) 返回参数说明

只需直接返回字符串

```language-text
success
```

### [#](#返回参数示例) 返回参数示例

```language-text
success
```

### [#](#结构体) 结构体

#### [#](#OrderInfo) OrderInfo

事件主体

| 参数     | 类型   | 描述   |
| -------- | ------ | ------ |
| order_id | number | 订单号 |

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 复制
- 问题反馈

[反馈](javascript:;)
