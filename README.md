# 广东梅州 IPTV 直播源

从 IPTV 网关 `http://120.198.86.186:9901/iptv/live/1000.json?key=txiptv` 抓取的频道表，已转成标准 m3u 并逐条测活。

整理日期：2026-12-16。共 109 个频道，实测可播 102 个，7 个源站返回 404。

## 文件

| 文件 | 说明 |
|---|---|
| `playlist.m3u` | 全量 109 个台，按 央视 / 卫视 / 广东本地 / 港澳台 / 少儿 / 影视剧场 / 其他 分组，失效台标 `[404失效]` |
| `alive.m3u` | 只保留实测可播的 102 个台，导入更干净 |
| `source/1000.json` | 原始 JSON（含 chid、num、typename 等字段） |
| `tools/convert.py` | 转换脚本，可复现或转换同结构的其它网关数据 |

## 订阅地址

```
https://raw.githubusercontent.com/SMXCXLM/Guangdong-IPTV/main/alive.m3u
https://cdn.jsdelivr.net/gh/SMXCXLM/Guangdong-IPTV@main/alive.m3u
https://smxcxlm.github.io/Guangdong-IPTV/alive.m3u
```

全量版把文件名换成 `playlist.m3u` 即可。PotPlayer / TVBox / 电视家 / Kodi / mpv 都能直接填地址。

## 频道分布

| 分组 | 数量 | 频道 |
|---|---|---|
| 央视 | 19 | CCTV1–17 高清全套、CCTV5+体育、CCTV5、CCTVNews、CCTV-16 |
| 卫视 | 36 | 广东、广东南方、湖南、浙江、江苏、东方、北京、深圳、安徽、天津、山东、江西、湖北、辽宁、黑龙江、贵州、四川、重庆、河北、东南、吉林、云南、广西、陕西、山西、内蒙古、青海、旅游、宁夏、西藏、新疆、甘肃、兵团、厦门、星空、三少 |
| 广东本地 | 24 | 五华1、梅县综合、梅州1、梅州2、山歌台、广场舞、珠江、广东新闻、广东公共、广东体育、广东经济科教、广东影视、平远综合、丰顺综合、惠州综合、惠州公共、河源新闻综合、潮州公共、广东南方购物、现代教育、中国教育、CETV1、中国交通、冬奧纪实 |
| 港澳台 | 6 | 翡翠台、明珠台、凤凰中文、天映频道、DBTV-1、频道 |
| 少儿 | 5 | 广东少儿、广东嘉佳卡通、卡酷少儿、金鹰卡通、少儿动画 |
| 影视剧场 | 10 | CHC家庭电影、CHC动作电影、CHC高清电影、G导视、梅州导视、新视觉、欢笑剧场、都市剧场、求索、汽摩 |
| 其他 | 2 | 金鹰纪实、上海纪实 |

## 格式

```
#EXTM3U
#EXTINF:-1 tvg-name="CCTV1高清" group-title="央视",CCTV1高清
http://120.198.86.186:9901/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0
```

- 原 JSON 的 `url` 是相对路径（`/tsfile/live/xxx.m3u8`），已补全为网关绝对地址。
- 原 JSON 的 `typename` 字段全部是「其它」，无参考价值，因此按频道名重新归类。
- 分片为相对路径，播放器按 m3u8 所在目录自动拼接。
- 若 JSON 里有 `url_standby` 备用地址，会以 `# ` 注释行紧跟在主地址后面。

## 转换脚本

```bash
python3 tools/convert.py source/1000.json -o playlist.m3u
python3 tools/convert.py "http://IP:9901/iptv/live/1000.json?key=txiptv" --base http://IP:9901
```

同结构的网关（湖南/广东联通、电信的 IPTV 都常见）都可以直接用，换 `--base` 即可。

## 备注

1. 仅抓取、转换与格式整理，仅供个人学习与技术研究，请勿商业传播。
2. 该网关未对本次测试来源做 IP 限制，102 个台全部返回有效 m3u8 且分片验流通过（`0x47` TS 头正常）。
3. 链接中的 `key/authid/playlive` 由运营商下发，可能随时失效；失效的 7 个台是源站已无该频道（404），不是格式问题。
