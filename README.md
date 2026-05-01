# Discord 번역 봇

채널별 타겟 언어를 지정하면, 해당 채널의 모든 메시지를 자동으로 번역합니다.
Google Translate 무료 API 사용 (API 키 불필요).

---

## 설치

```bash
pip install -r requirements.txt
```

## 설정

1. `.env.example` → `.env` 복사 후 토큰 입력
```
DISCORD_TOKEN=your_token_here
```

2. `config.py`에서 채널 ID와 타겟 언어 설정
```python
CHANNEL_TARGETS = {
    123456789012345678: "en",   # #global → 영어
    234567890123456789: "ko",   # #번역채널 → 한국어
}
```

채널 ID 확인: Discord 설정 → 고급 → 개발자 모드 ON → 채널 우클릭 → ID 복사

## 실행

```bash
python bot.py
```

---

## 슬래시 커맨드 (채널 관리 권한 필요)

| 커맨드 | 설명 |
|--------|------|
| `/settarget en` | 현재 채널 타겟을 영어로 설정 |
| `/settarget ko` | 현재 채널 타겟을 한국어로 설정 |
| `/removetarget` | 현재 채널 번역 감시 해제 |
| `/status` | 감시 중인 채널 목록 확인 |

## 지원 언어 코드

| 코드 | 언어 |
|------|------|
| `ko` | 한국어 |
| `en` | 영어 |
| `ja` | 일본어 |
| `zh-cn` | 중국어 간체 |
| `zh-tw` | 중국어 번체 |
| `fr` | 프랑스어 |
| `de` | 독일어 |
| `es` | 스페인어 |
| `ru` | 러시아어 |
| `vi` | 베트남어 |

그 외 Google Translate 지원 언어 코드 전부 사용 가능.

---

## Discord Developer Portal 봇 설정

1. https://discord.com/developers/applications → New Application
2. Bot 탭 → Token 복사 → `.env`에 입력
3. Bot 탭 → **Message Content Intent** ON
4. OAuth2 → URL Generator → `bot` + `applications.commands` 체크
5. Bot Permissions: `Read Messages`, `Send Messages`, `Embed Links`
6. 생성된 URL로 서버에 봇 초대
