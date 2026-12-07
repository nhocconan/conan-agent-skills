# Automation Recipes — Google Flow (`Veo 3.1 - Quality` + `Omni 1.1 Flash`), ElevenLabs & FFmpeg Mastering

## Table of contents

1. [§1. Google Flow (`Veo 3.1 - Quality` vs `Omni 1.1 Flash`) Playwright automation, Model Switching & Ingredient Rules (`:9222`)](#1-google-flow-veo-31---quality-vs-omni-11-flash-playwright-automation-model-switching--ingredient-rules-9222)
2. [§2. ElevenLabs (`eleven_v4`, SFX, Music) browser-session API & verified Vietnamese voice casts](#2-elevenlabs-eleven_v4-sfx-music-browser-session-api--verified-vietnamese-voice-casts)
3. [§3. Sample-accurate Native Lip-Sync Trimming (`Cut Before the Flap`), Radio Bandpass FX & sidechain ducking (`FFmpeg`)](#3-sample-accurate-native-lip-sync-trimming-cut-before-the-flap-radio-bandpass-fx--sidechain-ducking-ffmpeg)
4. [§4. Single Clean Master & 30-Second Episode Summary Shorts Assembly (`FFmpeg`)](#4-single-clean-master--30-second-episode-summary-shorts-assembly-ffmpeg)
5. [§5. 100% Clip-by-Clip Multimodal Self-Audit & Contact-Sheet QA](#5-100-clip-by-clip-multimodal-self-audit--contact-sheet-qa)

---

## §1. Google Flow (`Veo 3.1 - Quality` vs `Omni 1.1 Flash`) Playwright automation, Model Switching & Ingredient Rules (`:9222`)

### Critical Model Routing Constraint in Google Flow
- **`Veo 3.1 - Quality` (`100 credits`, `8s`, `16:9`)**: Does **NOT** accept `Ingredients` chips (`"You cannot use image ingredients with this model"`). If an `Ingredient` chip is left in the prompt box (`button[aria-label="Ingredient"]` shows `error\ncancel`), `button[aria-label="Start generation"]` will be **`disabled: true`**! Always click `button[aria-label="Clear prompt"]` and remove any `button[aria-label="Ingredient"]` chip before generating with `Veo 3.1 - Quality`.
- **`Omni 1.1 Flash` (`12 credits`, `8s`, `16:9`)**: Requires **Paired `Image Ingredient + Voice Ingredient` chips** (`1 Upload Image + 1 Voice`). Attaching a Voice Ingredient alone triggers `"An audio ingredient requires other ingredients to function"`.

```javascript
import pkg from '/Users/conan/gstack/node_modules/playwright-core/index.js';
import fs from 'fs';
const { chromium } = pkg;

async function dismissBackdrops(page) {
  await page.evaluate(() => {
    document.querySelectorAll('.cdk-overlay-backdrop').forEach(el => el.click());
  }).catch(() => {});
  await page.keyboard.press('Escape').catch(() => {});
  await page.waitForTimeout(300);
}

// Clear prompt AND any lingering Ingredient chips (mandatory before Veo 3.1 - Quality)
async function clearPromptAndIngredients(page) {
  await dismissBackdrops(page);
  const clearBtn = await page.$('button[aria-label="Clear prompt"]');
  if (clearBtn) {
    await clearBtn.click({ force: true });
    await page.waitForTimeout(450);
  }
  const ingCancel = await page.$('button[aria-label="Ingredient"]');
  if (ingCancel) {
    await ingCancel.click({ force: true }).catch(() => {});
    await page.waitForTimeout(350);
  }
  await dismissBackdrops(page);
}

// Switch between "Veo 3.1 - Quality" (100 cr) and "Omni 1.1 Flash" (12 cr)
async function switchFlowModel(page, targetModelName) {
  await dismissBackdrops(page);
  const pill = page.locator('button[aria-label="Settings trigger"], button:has-text("Video")').last();
  await pill.click({ force: true });
  await page.waitForTimeout(500);

  const modelDropdown = await page.$('button:has-text("Veo"), button:has-text("Omni")');
  if (modelDropdown) {
    await modelDropdown.click({ force: true });
    await page.waitForTimeout(500);
    const opt = await page.$(`[role="menuitem"]:has-text("${targetModelName}"), button:has-text("${targetModelName}")`);
    if (opt) {
      await opt.click({ force: true });
      await page.waitForTimeout(500);
    }
  }
  const dur8Btn = await page.$('button:has-text("8s")');
  if (dur8Btn) await dur8Btn.click({ force: true });
  const x1Btn = await page.$('button:has-text("x1")');
  if (x1Btn) await x1Btn.click({ force: true });
  await dismissBackdrops(page);
}

// Attach Paired Image + Voice Ingredients (for Omni 1.1 Flash native Vietnamese lip-sync)
async function attachPairedIngredients(page, refFileName, voiceName) {
  await clearPromptAndIngredients(page);
  if (!refFileName) return;

  const addIngBtn = await page.$('button[aria-label="Add ingredients to the prompt box"]');
  await addIngBtn.click({ force: true });
  await page.waitForTimeout(550);

  const uploadsTab = await page.$('.cdk-overlay-pane mat-list-item:has-text("Uploads")');
  if (uploadsTab) {
    await uploadsTab.click({ force: true });
    await page.waitForTimeout(500);
  }

  const refBtn = await page.$(`.cdk-overlay-pane button:has-text("${refFileName}")`);
  if (refBtn) {
    await refBtn.click({ force: true });
    await page.waitForTimeout(350);
    const addBtn = await page.$('.cdk-overlay-pane button:has-text("Add to prompt")');
    if (addBtn) {
      await addBtn.click({ force: true });
      await page.waitForTimeout(550);
    }
  }

  if (voiceName) {
    const isOpen = await page.locator('.cdk-overlay-pane').count();
    if (!isOpen) {
      await addIngBtn.click({ force: true });
      await page.waitForTimeout(500);
    }
    const voiceTab = await page.$('.cdk-overlay-pane mat-list-item:has-text("Voices")');
    if (voiceTab) {
      await voiceTab.click({ force: true });
      await page.waitForTimeout(550);
      await page.evaluate(async (vName) => {
        const pane = document.querySelector('.cdk-overlay-pane');
        if (!pane) return;
        const scrollables = Array.from(pane.querySelectorAll('*')).filter(el => el.scrollHeight > el.clientHeight);
        for (const s of scrollables) {
          for (let pos = 0; pos <= s.scrollHeight; pos += 250) {
            s.scrollTop = pos;
            await new Promise(r => setTimeout(r, 80));
            const match = Array.from(pane.querySelectorAll('button')).find(b => b.innerText.includes(vName));
            if (match) {
              match.click();
              return;
            }
          }
        }
      }, voiceName);
      await page.waitForTimeout(450);
      const addVoiceBtn = await page.$('.cdk-overlay-pane button:has-text("Add to prompt")');
      if (addVoiceBtn) {
        await addVoiceBtn.click({ force: true });
        await page.waitForTimeout(550);
      }
    }
  }
  await dismissBackdrops(page);
}
```

---

## §2. ElevenLabs (`eleven_v4`, SFX, Music) browser-session API & verified Vietnamese voice casts

### Browser-context API caller (`elevenlabs.io` tab on `:9222`)

```javascript
async function callElevenLabsAPI(elPage, endpoint, bodyObj) {
  const result = await elPage.evaluate(async ({ endpoint, bodyObj }) => {
    const fbKey = Object.keys(localStorage).find(k => k.startsWith("firebase:authUser:"));
    const token = JSON.parse(localStorage.getItem(fbKey)).stsTokenManager.accessToken;
    const res = await fetch(`https://api.us.elevenlabs.io${endpoint}`, {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
      },
      body: JSON.stringify(bodyObj)
    });
    if (!res.ok) {
      return { ok: false, status: res.status, error: await res.text() };
    }
    const bytes = new Uint8Array(await res.arrayBuffer());
    let binary = "";
    for (let i = 0; i < bytes.length; i += 8192) {
      binary += String.fromCharCode.apply(null, bytes.subarray(i, i + 8192));
    }
    return { ok: true, base64: btoa(binary) };
  }, { endpoint, bodyObj });

  if (!result.ok) throw new Error(`ElevenLabs HTTP ${result.status}: ${result.error}`);
  return Buffer.from(result.base64, 'base64');
}
```

### Verified Southern Vietnamese / Saigon Voice Cast (`model_id: "eleven_v4"`)

| Archetype | `voice_id` | Voice Name | Notes |
| --- | --- | --- | --- |
| **Saigon Narrator (Mature Male)** | `byrMF25Yaim0wRYKttbA` | *Thanh Nguyen - Warm Southern Narrator* | Nostalgic, cinematic Southern Vietnamese storyteller |
| **Calm Young Lead (18–25 Male)** | `cLSQf9obKb1Mqux9TbmD` | *Hung Do - Deep & Soulful* | Thoughtful, warm young Southern male |
| **Witty / Energetic Best Friend (18–25 Male)** | `9C60Jmbr7u257DlTSOL3` | *Văn Thức - Energetic Southern Male* | Lively, natural Saigon street-smart delivery |
| **Smart Young Heroine (18–25 Female)** | `Xi7XXVTwHkrvxPd6M7td` | *Anh Minh - Southern Young Female* | Clear, articulate, intelligent young Southern female |
| **Warm Father / Craftsman (45–55 Male)** | `yOZCH42H9HQLClmFpaK9` | *Anh Quan - Warm Vietnamese Male* | Calm, reassuring Southern middle-aged father |
| **Everyday Uncle / Guard (50s Male)** | `aBUeLcC22bdbkJgQdUSL` | *Thuong - Conversational Southern Male* | Authentic working-class Southern accent |
| **Complex Antagonist / Master (45–55 Male)** | `2G3KT0n4xucedtpsBlU2` | *Tung - Deep & Powerful Southern Male* | Deep, measured, psychologically weighty Southern male |
| **Composed Woman / Teacher (40s Female)** | `EMReIZ5lTnliUU7kH10X` | *Phuong Loan - Southern Mature Female* | Warm, authoritative Southern female |

---

## §3. Sample-accurate Native Lip-Sync Trimming (`Cut Before the Flap`), Radio Bandpass FX & sidechain ducking (`FFmpeg`)

Never stretch or mute speaking character clips. Trim every dialogue clip to its exact active speech window (`ss` to `to`), apply a clean borderless crop (`crop=1800:960:60:60,scale=1920:1080`), and preserve its native `0:a:0` stream mixed with low-level ambient room tone:

```python
# Trim dialogue clip to exact active speech window [ss, to] and remove any thin film-border mattes
vf_chain = (
    f"crop={crop_w}:{crop_h}:{crop_x}:{crop_y},"
    f"scale=1920:1080:flags=lanczos,fps=24,setsar=1,format=yuv420p,"
    f"fade=t=in:st=0:d=0.18,fade=t=out:st={dur - 0.18:.2f}:d=0.18"
)
af_chain = (
    f"afade=t=in:st=0:d=0.12,afade=t=out:st={dur - 0.15:.2f}:d=0.15,"
    f"loudnorm=I=-16:TP=-1.5:LRA=11"
)
```

---

## §4. Single Clean Master & 30-Second Episode Summary Shorts Assembly (`FFmpeg`)

Produce a **Single Clean Master (`*_MASTER.mp4`)** with zero burned-in subtitles, plus standalone **`30.0s` Episode Context/Summary Shorts (`TAN_SO_0_EP01_SHORT_30S.mp4` .. `EP08`)** combining `Veo 3.1 - Quality` signature visuals with an ElevenLabs narrator overview.

---

## §5. 100% Clip-by-Clip Multimodal Self-Audit & Contact-Sheet QA

Before final assembly, inspect **every individual `.mp4` clip** with `read_file` to verify:
1. Zero gibberish AI signage/text on walls, banners, newspapers, or meters.
2. 100% background continuity across shot/reverse-shot dialogue pairs.
3. Exact speech window (`[ss, to]`) so zero silent mouth-flapping survives into the edit.
