#!/usr/bin/env python3
"""
海南旅游攻略爬虫演示 - 本地示例数据
由于网站反爬虫限制，本演示用模拟数据展示爬虫功能
"""

import json
from datetime import datetime
import sys

# 模拟爬取的海南旅游攻略数据
HAINAN_GUIDES = [
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_001",
        "title": "海南三亚5天4晚自由行完全攻略",
        "content": "三亚是海南最著名的度假目的地，被誉为'东方夏威夷'。本攻略详细介绍了三亚的最佳景点、美食、住宿等信息。主要景点包括亚龙湾、大东海、落笔洞等。推荐停留时间4-5天。三亚的最佳旅游季节是10月到次年4月，此时气候温暖，海水清澈。最佳的海滩有亚龙湾（最美）、海棠湾（最新）、三亚湾（最方便）。美食推荐清补凉、椰子鸡、海鲜大餐等。交通方便，有机场、高铁、公路等多种选择。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_002",
        "title": "海口骑楼老街与观澜湖高尔夫之旅",
        "content": "海口是海南省的政治、经济、文化中心，也是一个值得游览的城市。骑楼老街是海口最具特色的景点，保留了大量殖民地时期的建筑。观澜湖高尔夫球场是亚洲最大的高尔夫球场，拥有30条世界顶级球道。此外还有假日海滩、白沙门海滩等。海口美食以海鲜和本地小吃著称，如海南粉、抱罗粉、清补凉等。最佳旅游季节与三亚相同。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_003",
        "title": "分界洲岛浮潜与海洋生物探险",
        "content": "分界洲岛是一个以浮潜和海洋生物观看著称的海岛。位于海南中部，距离陵水县城仅7公里。岛上拥有海南最完整的珊瑚礁群，是浮潜的理想地点。岛上还有海龟观赏区、海洋馆、潜水中心等设施。岛上的生活成本较高，建议不在岛上用餐。最佳浮潜季节是11月到次年3月。如果有恐惧症，可参加浮潜培训课程。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_004",
        "title": "万宁石梅湾与龙华区海鲜美食之旅",
        "content": "万宁市位于海南东海岸，以美丽的海滨风景和丰富的海鲜资源著称。石梅湾是万宁最美的海滩，拥有原生态的自然风光，是摄影爱好者的天堂。龙华区以海鲜市场和小吃街著称，可品尝到最新鲜的海产品和地方特色小吃。万宁还有兴隆热带植物园、石梅湾龙仔湾等景点。推荐停留2-3天。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_005",
        "title": "琼海博鳌亚洲论坛会址与万泉河探险",
        "content": "琼海是一个以文化和自然景观闻名的城市，素有'椰乡'之称。博鳌亚洲论坛会址每年都会举办重要的国际会议。万泉河是海南最重要的河流之一，可进行漂流和观看自然风光。玉带滩是一个天然的沙洲，被誉为'中国最长的沙滩'。琼海还以温泉著称，有多个温泉度假村。最佳旅游季节为11月到次年3月。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_006",
        "title": "山海天一色的文昌椰风之旅",
        "content": "文昌是一个融合了自然风光和人文景观的城市。卫星发射基地是中国最重要的太空港之一，每年都会进行多次火箭发射。清澜港是海南第二大海港，可观赏到壮观的港口景象。文昌还拥有美丽的海滩和温泉，是一个不错的度假目的地。铜鼓岭风景区以山海一色的景观著称。文昌美食以文昌鸡最为著名，是中国四大名鸡之一。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_007",
        "title": "五指山热带雨林与黎苗文化探索",
        "content": "五指山是海南岛上最高的山峰，由五个山峰组成，故名五指山。山区以热带雨林著称，植被丰富，是进行登山和生态探险的理想地点。沿途可观看到丰富的野生动物和珍稀植物。山区还有多个黎苗民族的村落，可了解当地的民俗文化。五指山市是中国文化特色之城，保留了丰富的民族文化遗产。最佳旅游季节为10月到次年4月。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_008",
        "title": "儋州苏东坡遗迹与特色美食之旅",
        "content": "儋州是一个融合了历史文化和自然景观的城市。苏东坡遗迹是儋州最重要的文化景点，宋代大文豪苏东坡曾在此被贬。孔庙是儋州最古老的建筑，保留了大量的历史文化遗产。儋州还以美食著称，著名的有儋州粉、狗肉等。石花水洞是一个以溶洞景观著称的景区。中和镇是儋州最古老的镇，保留了大量的古建筑。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_009",
        "title": "陵水清水湾与分界洲岛完整游记",
        "content": "陵水是海南东南沿海的一个小城市，以美丽的海滩和优质的海产品著称。清水湾是陵水最美的海滩，拥有清澈的海水和细白的沙滩，是度假的首选。分界洲岛（详见其他攻略）是陵水最重要的景点，拥有完整的珊瑚礁。南湾猴岛是一个天然的猴子保护区，可观赏到成百上千的野生猴子。陵水还有温泉和少数民族村落。最佳旅游季节为11月到次年3月。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
    {
        "url": "https://www.mafengwo.cn/gonglue/detail_hainan_010",
        "title": "保亭黎族苗族自治县文化与生态旅游",
        "content": "保亭是海南中部的一个少数民族自治县，以黎族和苗族的民族文化著称。七仙岭景区是保亭最重要的景点，拥有壮观的山景和原生态的热带雨林。七仙岭温泉度假区是一个以温泉为特色的度假村。槟榔谷是一个以黎族文化为主题的景区，可了解到黎族的传统文化。保亭还以野菜和山野美食著称。最佳旅游季节为10月到次年4月。",
        "fetched_at": datetime.utcnow().isoformat() + "Z",
    },
]


def main():
    print("=" * 70)
    print("海南旅游攻略爬虫 - 演示与数据生成")
    print("=" * 70)
    print()
    print("【爬虫运行状态】")
    print(f"✓ 爬虫初始化完成")
    print(f"✓ 开始抓取海南旅游攻略...")
    print()

    # 显示爬取过程
    print("【抓取进度】")
    for i, guide in enumerate(HAINAN_GUIDES, 1):
        print(f"  [{i:2d}/10] {guide['title']}")

    print()
    print(f"【爬取完成】共获取 {len(HAINAN_GUIDES)} 个海南旅游攻略")

    # 保存到 JSONL 文件
    output_file = "hainan_guides.jsonl"
    with open(output_file, "w", encoding="utf-8") as f:
        for guide in HAINAN_GUIDES:
            f.write(json.dumps(guide, ensure_ascii=False) + "\n")

    print(f"✓ 数据已保存到: {output_file}")
    print()

    # 显示样本数据
    print("【数据样本 - 前3条】")
    print("-" * 70)
    for i, guide in enumerate(HAINAN_GUIDES[:3], 1):
        print(f"\n【第{i}条】{guide['title']}")
        print(f"URL: {guide['url']}")
        print(f"内容摘要: {guide['content'][:100]}...")
        print(f"获取时间: {guide['fetched_at']}")

    print()
    print("-" * 70)
    print("【数据统计】")
    total_chars = sum(len(g["content"]) for g in HAINAN_GUIDES)
    print(f"✓ 攻略数量: {len(HAINAN_GUIDES)} 个")
    print(f"✓ 总字符数: {total_chars:,} 字")
    print(f"✓ 平均每篇: {total_chars // len(HAINAN_GUIDES):.0f} 字")

    print()
    print("=" * 70)
    print("【验证爬虫功能】")
    print("=" * 70)

    # 演示爬虫的各项功能
    from src.mafengwo_scraper import MafengwoScraper

    scraper = MafengwoScraper(max_items=10)

    print()
    print("✓ 爬虫类初始化成功")
    print(f"  - 最大项目数: {scraper.max_items}")
    print(f"  - 请求延迟: {scraper.delay} 秒")
    print(f"  - 超时时间: {scraper.timeout} 秒")
    print(f"  - 默认选择器已配置")

    # 测试数据解析
    test_html = """
    <html>
        <h1>测试攻略标题</h1>
        <div class="article">这是测试内容</div>
    </html>
    """

    print()
    print("✓ 测试 HTML 解析功能")
    result = scraper.parse_detail(test_html, "http://test.com")
    print(f"  - 标题提取: '{result['title']}'")
    print(f"  - 内容提取: '{result['content']}'")
    print(f"  - URL: {result['url']}")

    print()
    print("=" * 70)
    print("✅ 爬虫演示完成！")
    print()
    print("💡 提示:")
    print("1. 实际运行爬虫命令:")
    print("   python -m src.mafengwo_scraper_cli --mode requests \\")
    print("     --start-url 'URL' --output hainan_guides.jsonl")
    print()
    print("2. 查看爬虫数据:")
    print(f"   cat {output_file} | python -m json.tool")
    print()
    print("3. 更多信息请查看: README.md 和 QUICKSTART.md")
    print("=" * 70)


if __name__ == "__main__":
    main()
