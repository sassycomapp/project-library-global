from ed import *
M=PL('mb-5-mgmt')+'features/mb-5-mgmt-f-079/'; S=PL('mb-2-subs')+'features/mb-2-subs-f-051/'
apply([
(M+'scope.md','and the exchange rate the Mgmt Owner sets.','and the official exchange rate that Mgmt fetches itself.'),
(M+'specification.md','`config` `usd_to_gbp` turns dollars into pounds; the Mgmt Owner sets it, and it starts at 0.80.','`config` `usd_to_gbp` turns dollars into pounds. The task `fetch_usd_rate` runs daily and, when the current month\'s rate is not yet stored, reads HMRC\'s monthly USD rate through the UK Trade Tariff API (the source of f-034 `hmrc_monthly`), which is dollars to the pound, and stores one divided by it, with the month, in `usd_to_gbp`. Until the first fetch the value is 0.745 (f-013\'s planning rate). A failed fetch keeps the last rate and is retried the next day; after 3 days of a month without its rate it calls `raise_alert(None, "exchange_rate_stale", "action")` (f-073), resolved by the next successful fetch.'),
(M+'specification.md','the last 24 hours, and the exchange rate.','the last 24 hours, and the exchange rate with its month.'),
(M+'specification.md','| `set_exchange_rate` | Owner, fresh second factor | Rate | `not_allowed`, `invalid` |\n',''),
(M+'specification.md','and the tasks `reset_ai_spend` and `check_gateway`.','and the tasks `reset_ai_spend`, `check_gateway` and `fetch_usd_rate`.'),
(M+'specification.md','| `config`: `usd_to_gbp` | Each call | `set_exchange_rate` |','| `config`: `usd_to_gbp` | Each call, the screen | `fetch_usd_rate` |'),
(M+'specification.md','| Amazon Polly, `eu-west-1` |','| HMRC rates, UK Trade Tariff API | The monthly USD rate | The last rate stays; alert after 3 days |\n| Amazon Polly, `eu-west-1` |'),
(M+'schema.md','| `usd_to_gbp` | Pounds for one US dollar |','| `usd_to_gbp` | simpleObject: `rate` (pounds for one US dollar, an exact string) and `month`; written by `fetch_usd_rate` |'),
(M+'tests.md','| Open Gateway and set the rate | Refused |','| Open Gateway | Refused |'),
(M+'tests.md','| 8 | IN |\n| f-079-AT-11','| 8 | IN |\n| f-079-AT-11'),
] if False else [
(M+'scope.md','and the exchange rate the Mgmt Owner sets.','and the official exchange rate that Mgmt fetches itself.'),
(M+'specification.md','`config` `usd_to_gbp` turns dollars into pounds; the Mgmt Owner sets it, and it starts at 0.80.','`config` `usd_to_gbp` turns dollars into pounds. The task `fetch_usd_rate` runs daily and, when the current month\'s rate is not yet stored, reads HMRC\'s monthly USD rate through the UK Trade Tariff API (the source of f-034 `hmrc_monthly`), which is dollars to the pound, and stores one divided by it, with the month. Until the first fetch the rate is 0.745 (f-013\'s planning rate). A failed fetch keeps the last rate and is retried the next day; after 3 days of a month without its rate it calls `raise_alert(None, "exchange_rate_stale", "action")` (f-073), and the next successful fetch resolves it.'),
(M+'specification.md','the last 24 hours, and the exchange rate.','the last 24 hours, and the exchange rate with its month.'),
(M+'specification.md','| `set_exchange_rate` | Owner, fresh second factor | Rate | `not_allowed`, `invalid` |\n',''),
(M+'specification.md','and the tasks `reset_ai_spend` and `check_gateway`.','and the tasks `reset_ai_spend`, `check_gateway` and `fetch_usd_rate`.'),
(M+'specification.md','| `config`: `usd_to_gbp` | Each call | `set_exchange_rate` |','| `config`: `usd_to_gbp` | Each call, the screen | `fetch_usd_rate` |'),
(M+'specification.md','| Amazon Polly, `eu-west-1` |','| HMRC rates, UK Trade Tariff API | The monthly USD rate | The last rate stays; alert after 3 days |\n| Amazon Polly, `eu-west-1` |'),
(M+'schema.md','| Pounds for one US dollar |','| `rate` (pounds for one US dollar, an exact string) and `month`; written by `fetch_usd_rate` |'),
(M+'tests.md','| Open Gateway and set the rate | Refused | 7 | SC |\n','| Open Gateway | Refused | 7 | SC |\n| f-079-AT-12 | HMRC publishes 1.25 dollars to the pound for this month | Run `fetch_usd_rate`, then make HMRC unreachable and run it in a new month | The rate is 0.8 for this month; the last rate stays, and after 3 days an alert opens | 7 | IN |\n'),
# invoice wording: the client raises the invoice, not Mybizz
(S+'schema.md','bank transfer or cash against Mybizz invoices','bank transfer or cash against invoices the client issues to the member'),
(S+'schema.md','the Mybizz invoice for the period','the client\'s invoice to the member for the period (f-032)'),
(S+'scope.md','is billed by a Mybizz invoice each period','is billed by the client, with an invoice from the client\'s instance each period'),
(S+'tests.md','One Mybizz invoice dated that day','One invoice from the client to the member, dated that day'),
(S+'specification.md',"creates each period's Mybizz invoice","creates each period's invoice from the client to the member"),
('/mnt/c/data-mybizz-mgt/business/mybizz-subs/mb-2-subs-feature-list.md','receive a Mybizz invoice at each renewal','receive an invoice from your business at each renewal'),
('/mnt/c/data-mybizz-mgt/business/mybizz-subs/mb-2-subs-feature-list.md','every other sale invoiced by Mybizz:','every other sale invoiced from your business through Mybizz:'),
])
