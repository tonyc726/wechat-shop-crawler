# 查询大陆银行省份列表

> https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetprovince.html

**文档路径**: API 接口 > 资金结算 > 银行卡 > 查询大陆银行省份列表

---

API 接口 / 资金结算 / 银行卡 / 查询大陆银行省份列表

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

API 接口 /资金结算 /银行卡 /查询大陆银行省份列表 /

# [#](#查询大陆银行省份列表) 查询大陆银行省份列表

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：ecgetprovince

可通过该接口查询大陆银行省份列表

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/shop/funds/getprovince?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：85、138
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

| 参数名      | 类型     | 说明     |
| ----------- | -------- | -------- |
| data        | objarray | 省份信息 |
| total_count | number   | 总数     |
| errmsg      | string   | 错误信息 |
| errcode     | number   | 错误码   |

### [#](#Res-data-Array-Object-Payload) Res.data(Array) `Object Payload`

省份信息

| 参数名        | 类型   | 说明                           |
| ------------- | ------ | ------------------------------ |
| province_name | string | 省份简称                       |
| province_code | number | 省份编码（可用于获取城市列表） |

## [#](#_4-注意事项) 4. 注意事项

调用接口时传空的json串即可。

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
}
```

返回示例

```language-json
{
"data": [
{
"province\_code": 1,
"province\_name": "北京市"
},
{
"province\_code": 2,
"province\_name": "上海市"
},
{
"province\_code": 3,
"province\_name": "天津市"
},
{
"province\_code": 4,
"province\_name": "重庆市"
},
{
"province\_code": 5,
"province\_name": "河北省"
},
{
"province\_code": 6,
"province\_name": "山西省"
},
{
"province\_code": 7,
"province\_name": "内蒙古"
},
{
"province\_code": 8,
"province\_name": "辽宁省"
},
{
"province\_code": 9,
"province\_name": "吉林省"
},
{
"province\_code": 10,
"province\_name": "黑龙江省"
},
{
"province\_code": 11,
"province\_name": "江苏省"
},
{
"province\_code": 12,
"province\_name": "浙江省"
},
{
"province\_code": 13,
"province\_name": "安徽省"
},
{
"province\_code": 14,
"province\_name": "福建省"
},
{
"province\_code": 15,
"province\_name": "江西省"
},
{
"province\_code": 16,
"province\_name": "山东省"
},
{
"province\_code": 17,
"province\_name": "河南省"
},
{
"province\_code": 18,
"province\_name": "湖北省"
},
{
"province\_code": 19,
"province\_name": "湖南省"
},
{
"province\_code": 20,
"province\_name": "广东省"
},
{
"province\_code": 21,
"province\_name": "广西"
},
{
"province\_code": 22,
"province\_name": "海南省"
},
{
"province\_code": 23,
"province\_name": "四川省"
},
{
"province\_code": 24,
"province\_name": "贵州省"
},
{
"province\_code": 25,
"province\_name": "云南省"
},
{
"province\_code": 26,
"province\_name": "西藏"
},
{
"province\_code": 27,
"province\_name": "陕西省"
},
{
"province\_code": 28,
"province\_name": "甘肃省"
},
{
"province\_code": 29,
"province\_name": "宁夏"
},
{
"province\_code": 30,
"province\_name": "青海省"
},
{
"province\_code": 31,
"province\_name": "新疆"
}
],
"total\_count": 31,
"errmsg": "ok",
"errcode": 0
}
```

## [#](#_6-错误码) 6. 错误码

此接口没有特殊错误码，可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

## [#](#_7-适用范围) 7. 适用范围

本接口在不同账号类型下的可调用情况：

| 小程序 | 微信小店 |
| ------ | -------- |
| ✔      | ✔        |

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
  - data(Array)

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
