# acquaco-linki-renderings
## Linki image restore (Acquaco)

Restores Linki product images that broke in the Dec 20 Rithum push.
Flow: ChatGPT delivers approved images to the shared Drive handoff folder →
`linki/grab.py` copies them into `linki/<MODEL>/` → `linki/restore.py MODEL SKU...`
uploads each to S3 (`final/<MODEL>/<SKU>.jpg`, SHA-checked), sets Rithum
`ITEMIMAGEURL1`, reads it back, and Rithum pushes to Shopify.

- `linki/timing.log` and `linki/restore_*.out`: per-model results and timings.
- Not in git (kept local only): product images, Rithum/Shopify data exports
  (`all_products.json` etc.), the S3 upload link (`aws/`) and any tokens.
- Credentials come from environment variables (`RITHUM_*`), never from files in the repo.
