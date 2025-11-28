# 获取面单标准模板

> https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_get_template_config.html

**文档路径**: API 接口 > 物流发货 > 电子面单 > 获取面单标准模板

---

API 接口 / 物流发货 / 电子面单 / 获取面单标准模板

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

API 接口 /物流发货 /电子面单 /获取面单标准模板 /

# [#](#获取面单标准模板) 获取面单标准模板

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：ewaybill_get_template_config

可通过该接口获取面单标准模板

相关文档：
[微信小店「电子面单操作」使用指南](https://store.weixin.qq.com/chengzhang/webdoc/wiki/540/8928bda6d81898f4/growth_center_manual_for_store)

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/logistics/ewaybill/biz/template/config?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：130、159、192
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

无

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型     | 说明                                                                       |
| ------- | -------- | -------------------------------------------------------------------------- |
| errcode | number   | 错误码                                                                     |
| errmsg  | string   | 错误信息                                                                   |
| config  | objarray | 所有快递公司模板信息汇总，delivery_id为快递公司id，template_type为模版类型 |

### [#](#Res-config-Array-Object-Payload) Res.config(Array) `Object Payload`

所有快递公司模板信息汇总，delivery_id为快递公司id，template_type为模版类型

| 参数名        | 类型   | 说明                             |
| ------------- | ------ | -------------------------------- |
| type          | string | 模板类型 默认填 "single"         |
| desc          | string | 模板描述 默认填 "一联单标准模板" |
| width         | number | 面单宽度，（单位毫米）           |
| height        | number | 面单高度，（单位毫米）           |
| url           | string | 标准模板                         |
| custom_config | object | 自定义模板配置                   |

### [#](#Res-config-Array-custom-config-Object-Payload) Res.config(Array).custom_config `Object Payload`

自定义模板配置

| 参数名 | 类型   | 说明                                           |
| ------ | ------ | ---------------------------------------------- |
| width  | number | 自定义区域宽度，（单位px, 10px = 1毫米）       |
| height | number | 自定义区域高度，（单位px, 10px = 1毫米）       |
| top    | number | 自定义区域到顶部距离，（单位px, 10px = 1毫米） |
| left   | number | 自定义区域到左边距离，（单位px, 10px = 1毫米） |

## [#](#_4-注意事项) 4. 注意事项

- 调用接口时传空的json串即可；
- 面单标准模板是由平台提供的统一的标准面单模板，全局通用。

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"config": {
"YTO": {
"single": {
"type": "single",
"desc": "一联单标准模板",
"width": 76,
"height": 130,
"url": "https://res.wx.qq.com/shop/public/2023-10-23/f81ed53c-8c35-4ea7-b4ec-9ac8d283c9a5.html",
"custom\_config": {
"width": 656,
"height": 300,
"top": 900,
"left": 60
}
}
},
"ZTO": {
"single": {
"type": "single",
"desc": "一联单标准模板",
"width": 76,
"height": 130,
"url": "https://res.wx.qq.com/shop/public/2023-10-23/e500a351-d668-4851-97ff-79137f76cae0.html",
"custom\_config": {
"width": 656,
"height": 300,
"left": 60,
"top": 930
}
}
},
"YUNDA": {
"single": {
"type": "single",
"desc": "一联单标准模板",
"width": 76,
"height": 130,
"url": "https://res.wx.qq.com/shop/public/2023-10-23/29c184fa-5708-45e3-8332-426d9cd59d89.html",
"custom\_config": {
"width": 656,
"height": 340,
"left": 60,
"top": 884
}
}
},
"JTSD": {
"single": {
"type": "single",
"desc": "一联单标准模板",
"width": 76,
"height": 130,
"url": "https://res.wx.qq.com/shop/public/2023-10-23/53dbf069-f44d-44f3-9113-6cae2bd9d536.html",
"custom\_config": {
"width": 656,
"height": 300,
"top": 865,
"left": 60
}
}
},
"STO": {
"single": {
"type": "single",
"desc": "一联单标准模板",
"width": 76,
"height": 130,
"url": "https://res.wx.qq.com/shop/public/2023-10-23/baefa5e0-eeef-41e4-b513-12eee76f9975.html",
"custom\_config": {
"width": 712,
"height": 300,
"left": 24,
"top": 754
}
}
}
}
}
```

## [#](#_6-错误码) 6. 错误码

此接口没有特殊错误码，可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

## [#](#_7-适用范围) 7. 适用范围

本接口在不同账号类型下的可调用情况：

| 微信小店 | 小店供货商 |
| -------- | ---------- |
| ✔        | ✔          |

- ✔：该账号可调用此接口
- 其他未明确声明的账号类型，如无特殊说明，均不可调用此接口；

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 1. 调用方式
  - HTTPS 调用
  - 云调用
  - 第三方调用

- 2. 请求参数
  - 查询参数
  - 请求体

- 3. 返回参数
  - 返回体
  - config(Array)
  - config(Array).custom_config

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
