# 更新面单模版

> https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_updatetemplate.html

**文档路径**: API 接口 > 物流发货 > 电子面单 > 更新面单模版

---

API 接口 / 物流发货 / 电子面单 / 更新面单模版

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

API 接口 /物流发货 /电子面单 /更新面单模版 /

# [#](#更新面单模版) 更新面单模版

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：ewaybill_updatetemplate

可通过该接口更新面单模板

相关文档：
[微信小店「电子面单操作」使用指南](https://store.weixin.qq.com/chengzhang/webdoc/wiki/540/8928bda6d81898f4/growth_center_manual_for_store)

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/logistics/ewaybill/biz/template/update?access\_token=ACCESS\_TOKEN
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

| 参数名      | 类型   | 必填 | 说明         |
| ----------- | ------ | ---- | ------------ |
| delivery_id | string | 是   | 快递公司编码 |
| info        | object | 是   | 模板信息     |

### [#](#Body-info-Object-Payload) Body.info `Object Payload`

模板信息

| 参数名        | 类型     | 必填 | 说明                                        |
| ------------- | -------- | ---- | ------------------------------------------- |
| template_id   | string   | 是   | 模板id                                      |
| template_name | string   | 是   | 模板名, 同一快递公司下不可重复              |
| template_desc | string   | 否   | 模板描述 默认填 "一联单标准模板"            |
| template_type | string   | 否   | 模板类型 默认填 "single"                    |
| options       | objarray | 是   | 模板信息选项，总数必须为8个，顺序按照数组序 |
| is_default    | boolean  | 是   | 是否为该快递公司默认模板                    |

### [#](#Body-info-options-Array-Object-Payload) Body.info.options(Array) `Object Payload`

模板信息选项，总数必须为8个，顺序按照数组序

| 参数名    | 类型    | 必填 | 说明                                            |
| --------- | ------- | ---- | ----------------------------------------------- |
| option_id | number  | 是   | 信息类型，填0-7, 不得重复，枚举值详情请参考下文 |
| font_size | number  | 是   | 打印字号，0 默认大小，1 加大                    |
| is_bold   | boolean | 否   | 字体是否加粗                                    |
| is_open   | boolean | 否   | 是否选用此信息                                  |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 说明     |
| ------- | ------ | -------- |
| errcode | number | 错误码   |
| errmsg  | string | 错误信息 |

## [#](#_4-注意事项) 4. 注意事项

该接口为原地覆盖写入，发起更新面单模板请求时请带上所有字段。

**option_id信息类型**

| 枚举值 | 描述                    |
| ------ | ----------------------- |
| 0      | 商品总数量              |
| 1      | 商品名称+规格+编码+数量 |
| 2      | 商品名称+规格+数量      |
| 3      | 商品名称+数量           |
| 4      | 店铺名称                |
| 5      | 订单号                  |
| 6      | 买家留言                |
| 7      | 卖家备注                |

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"delivery\_id": "xxxx",
"info": {
"template\_id": "6xxxxxxxxx1",
"template\_name": "name\_xxxx",
"template\_desc": "快递一联单",
"template\_type": "single",
"options": [{
"option\_id": 0,
"font\_size": 0,
"is\_bold": false,
"is\_open": false
},
{
"option\_id": 1,
"font\_size": 0,
"is\_bold": false,
"is\_open": true
},
{
"option\_id": 2,
"font\_size": 0,
"is\_bold": false,
"is\_open": false
},
{
"option\_id": 3,
"font\_size": 0,
"is\_bold": false,
"is\_open": false
},
{
"option\_id": 4,
"font\_size": 0,
"is\_bold": false,
"is\_open": true
},
{
"option\_id": 5,
"font\_size": 0,
"is\_bold": false,
"is\_open": true
},
{
"option\_id": 6,
"font\_size": 0,
"is\_bold": false,
"is\_open": true
},
{
"option\_id": 7,
"font\_size": 0,
"is\_bold": false,
"is\_open": true
}
],
"is\_default": true
}
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok"
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码   | 错误描述                     |
| -------- | ---------------------------- |
| 10025102 | 快递公司不支持               |
| 10025103 | 同一快递公司下，模板id重复   |
| 10025104 | 同一快递公司下 模板名重复    |
| 10025105 | 模板名太长，size > 200       |
| 10025106 | 模板ID不存在                 |
| 10025107 | options 长度错误             |
| 10025108 | options.option_id 参数不合法 |
| 10025109 | 模板名为空                   |
| 10025110 | 模板ID为空                   |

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
  - info
  - info.options(Array)

- 3. 返回参数
  - 返回体

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
