# 广东 IPTV 直播源

从 IPTV 网关 `/iptv/live/1000.json` 频道表整理的 m3u 播放列表，逐条测活。整理日期：2026-12-17。

## 目录结构

| 路径 | 源站 | 频道数 | 实测可播 |
|---|---|---|---|
| `/`（根目录） | `120.198.86.186:9901`（梅州） | 109 | 102 |
| `province/` | `49.234.31.101:7316`（省网：广东卫视/珠江/南方 + 深圳、揭阳、云浮、肇庆、清远、河源） | 104 | 58 |

每个目录下都有 `playlist.m3u`（全量，失效标注）、`alive.m3u`（仅可播）、`source/1000.json`（原始 JSON）。

## 订阅地址

**梅州源 · 102 台可播**

```
https://cdn.jsdelivr.net/gh/SMXCXLM/Guangdong-IPTV@main/alive.m3u
https://raw.githubusercontent.com/SMXCXLM/Guangdong-IPTV/main/alive.m3u
https://smxcxlm.github.io/Guangdong-IPTV/alive.m3u
```

**省网源 · 58 台可播**

```
https://cdn.jsdelivr.net/gh/SMXCXLM/Guangdong-IPTV@main/province/alive.m3u
https://raw.githubusercontent.com/SMXCXLM/Guangdong-IPTV/main/province/alive.m3u
https://smxcxlm.github.io/Guangdong-IPTV/province/alive.m3u
```

全量版把 `alive.m3u` 换成 `playlist.m3u`。PotPlayer / TVBox / 电视家 / Kodi / mpv 均可直接填地址。

## 梅州源（109 台）

按 央视 19 / 卫视 36 / 广东本地 24 / 港澳台 6 / 少儿 5 / 影视剧场 10 / 其他 2 分组。

- 央视：CCTV1–17 全套高清、CCTV5+、CCTVNews、CCTV-16
- 卫视：广东、广东南方、湖南、浙江、江苏、东方、北京、深圳、安徽、天津、山东、江西、湖北、辽宁、黑龙江、贵州、四川、重庆、河北、东南、吉林、云南、广西、陕西、山西、内蒙古、青海、旅游、宁夏、西藏、新疆、甘肃、兵团、厦门、星空、三少
- 广东本地：五华1、梅县综合、梅州1、梅州2、山歌台、广场舞、珠江、广东新闻、广东公共、广东体育、广东经济科教、广东影视、平远综合、丰顺综合、惠州综合、惠州公共、河源新闻综合、潮州公共、广东南方购物、现代教育、中国教育、CETV1、中国交通、冬奧纪实
- 港澳台：翡翠台、明珠台、凤凰中文、天映频道、DBTV-1、频道
- 少儿：广东少儿、广东嘉佳卡通、卡酷少儿、金鹰卡通、少儿动画
- 影视剧场：CHC 家庭/动作/高清电影、G 导视、梅州导视、新视觉、欢笑剧场、都市剧场、求索、汽摩

失效 7 个（源站 404）：每日影院HD、炫动卡通、河源公共高清、澳亚卫视、收视指南、魅力时尚、热播剧场。

## 省网源（104 台）

按 央视 17 / 卫视 33 / 广东本地 30 / 影视剧场 16 / 少儿 6 / 其他 2 分组，实际可播：

- 央视 15：CCTV-2/3/5/5+/6/7/8/9/10/11/12/13/14/15/17 高清
- 卫视 30：广东、湖南、浙江、江苏、东方、北京、深圳、天津、山东、江西、湖北、辽宁、黑龙江、贵州、四川、安徽、重庆、河北、东南、吉林、广西、三沙、河南、云南、旅游、宁夏、西藏、新疆、甘肃、兵团
- 广东本地 8：广东新闻、广东公共、南方一/二/四/五、CETV1、中国教育
- 少儿 4：卡酷、金鹰、炫动、嘉佳卡通
- 影视剧场 1：金鹰纪实

**注意**：这个网关的 JSON 里列了 46 个台但实际没有流，请求返回 HTTP 404，已在 `playlist.m3u` 标 `[404失效]`。主要集中在深圳（都市/电视剧/公共/娱乐/少儿/宝安/东部/龙岗/众创/财经/体育）、揭阳、云浮、肇庆、清远、河源各地市台，以及 CCTV-1、CCTV-4、CHC高清电影、风云/怀旧/第一剧场系列。这些台的编号在网关里存在，但取流一律 404，重试无效，属于源站内容缺失，不是参数或网络问题。

## 格式

```
#EXTM3U
#EXTINF:-1 tvg-name="CCTV1高清" group-title="央视",CCTV1高清
http://120.198.86.186:9901/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0
```

- 原 JSON 的 `url` 是相对路径（`/tsfile/live/xxx.m3u8`），已补全为网关绝对地址。
- `typename` 字段区分度很差（多为「其它」），统一按频道名重新归类。
- 若 JSON 带 `url_standby`，备用地址会以 `# ` 注释行紧跟主地址。
- 分片为相对路径，播放器按 m3u8 所在目录自动拼接。

## 转换脚本

```bash
python3 tools/convert.py province/source/1000.json --base http://49.234.31.101:7316 -o province/playlist.m3u
python3 tools/convert.py "http://IP:端口/iptv/live/1000.json?key=txiptv" --base http://IP:端口
```

同结构的网关（各地联通/电信/广电 IPTV 常见）都能直接转换，换 `--base` 即可。脚本只做格式转换，不做测活；失效标注是另外逐条请求判断的。

## 测活方式

1. 先按地址提 TCP 连接（3 秒超时）快速过滤不可达主机；
2. 对可连主机请求 m3u8，检查返回体是否含 `#EXTM3U`（最多重试 2 次）；
3. 对通过者再取第一个分片前 1KB，确认是 `0x47` 开头的 MPEG-TS。

三步全过才算「可播」，所以 `alive.m3u` 里的都是真流。

## 备注

1. 仅抓取、转换与格式整理，仅供个人学习与技术研究，请勿商业传播。
2. 链接中的 `key/authid/playlive` 由运营商下发，可能随时失效。
3. 两个网关对本次测试来源都未做 IP 限制，可播台均能直连拉流。
