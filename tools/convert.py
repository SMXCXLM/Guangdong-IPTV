#!/usr/bin/env python3
"""把 IPTV 网关的 /iptv/live/1000.json 频道表转成标准 m3u。

用法:
    python3 convert.py <json文件或URL> [--base http://IP:PORT] [-o playlist.m3u]

JSON 结构（湖南/广东联通、电信 IPTV 常见）:
    {"code":0,"count":109,"data":[{"name":"CCTV1高清","num":1,
      "url":"/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0",
      "url_standby":"","typename":"其它","chid":1020}, ...]}
"""
import json, sys, urllib.request

BASE_DEFAULT = "http://120.198.86.186:9901"
ORDER = ["央视", "卫视", "广东本地", "港澳台", "少儿", "影视剧场", "其他"]


def group_of(name):
    n = name.strip()
    t = n.lower()
    if "cctv" in t and "chc" not in t:
        return "央视"
    if "卫视" in n:
        return "卫视"
    if any(k in n for k in ("卡通", "少儿", "卡酷", "动画")):
        return "少儿"
    if any(k in n for k in ("剧场", "影院", "电影", "CHC", "导视", "新视觉",
                            "求索", "汽摩", "时尚", "收视指南", "欢笑", "都市剧",
                            "纪实", "地理", "足球", "台球", "高尔夫", "怀旧",
                            "音乐", "文化", "第一剧场", "电视剧")):
        return "影视剧场"
    if any(k in n for k in ("翡翠", "明珠", "凤凰", "天映", "星空", "澳亚", "DBTV")):
        return "港澳台"
    if any(k in n for k in ("广东", "梅州", "五华", "梅县", "平远", "丰顺", "河源",
                            "惠州", "潮州", "珠江", "山歌", "嘉佳", "冬奧",
                            "深圳", "揭阳", "云浮", "肇庆", "清远", "南方",
                            "宝安", "龙岗", "众创", "东莞", "中山", "珠海", "佛山",
                            "汕头", "韶关", "湛江", "茂名", "阳江", "江门", "汕尾",
                            "清远", "连州", "肇庆",
                            "中国教育", "CETV", "现代教育", "中国交通", "广场舞")):
        return "广东本地"
    return "其他"


def load(src):
    if src.startswith("http"):
        raw = urllib.request.urlopen(src, timeout=20).read().decode("utf-8-sig")
    else:
        raw = open(src, encoding="utf-8-sig").read()
    return json.loads(raw)["data"]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    base = BASE_DEFAULT
    out_path = "playlist.m3u"
    args = sys.argv[2:]
    for i, a in enumerate(args):
        if a == "--base":
            base = args[i + 1].rstrip("/")
        elif a == "-o":
            out_path = args[i + 1]

    items = []
    for x in load(src):
        url = x.get("url") or ""
        if not url:
            continue
        if not url.startswith("http"):
            url = base + url
        sb = x.get("url_standby") or ""
        if sb and not sb.startswith("http"):
            sb = base + sb
        items.append(dict(name=x.get("name", "未命名").strip(),
                          grp=group_of(x.get("name", "")),
                          url=url, sb=sb, num=x.get("num", 0)))

    lines = ["#EXTM3U", "# 源站 %s   由 tools/convert.py 生成" % base]
    for g in ORDER:
        for it in sorted([i for i in items if i["grp"] == g], key=lambda i: i["num"]):
            lines.append('#EXTINF:-1 tvg-name="%s" group-title="%s",%s'
                         % (it["name"], g, it["name"]))
            lines.append(it["url"])
            if it["sb"]:
                lines.append("# " + it["sb"])
    open(out_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("写入 %d 个频道 -> %s" % (len(items), out_path))


if __name__ == "__main__":
    main()
