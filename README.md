# Naver API

[English](#english) · [中文](#中文)

## English

This repo reads public Naver data with Python or curl. You can search Naver Blog and Cafe posts by keyword and read a post's full text and comments. You need one EveryInfra API key. You do not need a Naver account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 3 capabilities cost $1.39 to $20.79 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Naver API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### Quick start

```bash
git clone https://github.com/everyinfra/naver-api.git
cd naver-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "서울 맛집" --out posts.csv
python main.py post "<post url>" --out post.json
python main.py comments "<post url>" --out comments.csv
```

- For `post` and `comments`, pass a Naver Blog or Cafe post link; use the `url` from a `search` result. Naver Place links are not accepted.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"naver","action":"search","params":{"keyword":"서울 맛집"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `post` and `comments` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `post` | $1.39 |
| `comments` | $20.79 |

- Billing is per call, about $0.0014 to $0.021 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `search` is billed by the rows you ask for: every 10 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>
- Prices for the 1 other Naver capability are on the platform page: <https://everyinfra.com/en/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `source` | Source. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `has_video` | Whether the item has a video. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `mentioned_places` | Places mentioned in the text, each with name, address, phone, category and latitude/longitude; the field is absent when there are none. |
| `tags` | Array of tags. |

All parameters and fields: <https://everyinfra.com/en/naver-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

#### `post` (post details)

| Field | Meaning |
|---|---|
| `source` | Source. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `url` | Link to the record on the platform. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `author_name` | Author's display name. |
| `author_url` | Link to the author's profile on the platform. |
| `category` | Category name in the platform's own taxonomy, not normalized across platforms. |
| `like_count` | Likes. null means the platform or this capability does not disclose it; it is not 0. |
| `comment_count` | Comments. null means not disclosed, not 0. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `has_video` | Whether the item has a video. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `mentioned_places` | Places mentioned in the text, each with name, address, phone, category and latitude/longitude; the field is absent when there are none. |

All parameters and fields: <https://everyinfra.com/en/naver-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

#### `comments` (comments)

| Field | Meaning |
|---|---|
| `author_name` | Author's display name. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `is_reply` | Whether the item is a reply. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `post_url` | Link to the post this comment belongs to (comments). |

All parameters and fields: <https://everyinfra.com/en/naver-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### FAQ

**Do I need a Naver account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

**Can I connect the Naver API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>.

**What legal points apply when I use Naver data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Naver data can I get?**

The EveryInfra Naver API has 4 capabilities:

- keyword search
- post details
- comments
- reviews

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "서울 맛집" --out posts.csv` | 2026-12-06 09:34 | 10 | $0.001389 |
| `python main.py post "<post url>" --out post.json` | 2026-12-06 09:34 | 1 | $0.001389 |
| `python main.py comments "<post url>" --out comments.csv` | 2026-12-06 09:35 | 16 | $0.020792 |

## 中文

本仓库用 Python 或 curl 读 Naver 公开数据：按关键词搜 Naver 博客和 Cafe 文章，读文章正文和评论。只需一把 EveryInfra API Key，不用 Naver 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 3 个能力每千次 $1.39 到 $20.79，失败和空结果不收费。Naver 共 4 个能力：<https://everyinfra.com/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### 快速开始

```bash
git clone https://github.com/everyinfra/naver-api.git
cd naver-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "서울 맛집" --out posts.csv
python main.py post "<文章链接>" --out post.json
python main.py comments "<文章链接>" --out comments.csv
```

- `post` 和 `comments` 传具体的 Naver Blog 或 Cafe 文章链接，用 `search` 结果里的 `url`；不收 Naver Place 商户链接。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"naver","action":"search","params":{"keyword":"서울 맛집"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`post`、`comments` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 单条内容 | `post` | $1.39 |
| 评论 | `comments` | $20.79 |

- 按调用次数计费，每次约 $0.0014 到 $0.021；失败、空结果、参数错误和鉴权失败都不收费。
- `search` 按要的条数计费，每 10 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>
- Naver 其他 1 个能力的单价见平台页 <https://everyinfra.com/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `source` | 来源。 |
| `title` | 标题。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `has_video` | 是否有视频。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `image_urls` | 图片链接数组，按平台展示顺序；没有图片时不出现这个字段。 |
| `mentioned_places` | 文中提到的地点，每项含名称、地址、电话、分类和经纬度；没有时不出现这个字段。 |
| `tags` | 标签数组。 |

完整参数和字段：<https://everyinfra.com/naver-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

#### `post`（单条内容）

| 字段 | 含义 |
|---|---|
| `source` | 来源。 |
| `title` | 标题。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_url` | 作者在原平台的主页链接。 |
| `category` | 分类名称，取值为原平台的分类体系，未做跨平台归一。 |
| `like_count` | 点赞数。 |
| `comment_count` | 评论数。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `has_video` | 是否有视频。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `image_urls` | 图片链接数组，按平台展示顺序；没有图片时不出现这个字段。 |
| `mentioned_places` | 文中提到的地点，每项含名称、地址、电话、分类和经纬度；没有时不出现这个字段。 |

完整参数和字段：<https://everyinfra.com/naver-api/post?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

#### `comments`（评论）

| 字段 | 含义 |
|---|---|
| `author_name` | 作者昵称（显示名）。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `is_reply` | 是否为回复。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `post_url` | 这条评论所属帖子的链接（comments）。 |

完整参数和字段：<https://everyinfra.com/naver-api/comments?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### 常见问题

**调用时要不要提供 Naver 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

**能把 Naver 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>。

**用 Naver 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Naver 的哪些数据？**

Naver 有 4 个能力：关键词搜索、单条内容、评论、评价。每个能力的参数和返回字段见平台页 <https://everyinfra.com/naver-api?utm_source=github&utm_medium=example_repo&utm_campaign=naver-api>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "서울 맛집" --out posts.csv` | 2026-12-06 09:34 | 10 | $0.001389 |
| `python main.py post "<文章链接>" --out post.json` | 2026-12-06 09:34 | 1 | $0.001389 |
| `python main.py comments "<文章链接>" --out comments.csv` | 2026-12-06 09:35 | 16 | $0.020792 |

`post` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "title": "[서울 맛집투어 18탄] 잠실 초밥 \"스시준\" 스페셜초밥 12p 내돈내산 솔직후기 (가격·주차·메뉴·웨이팅)",
  "category": "서울",
  "like_count": 0,
  "comment_count": 10,
  "posted_at": "2026-11-06T15:00:00"
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
