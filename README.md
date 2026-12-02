# Bergfex Snow Report Integration for Home Assistant

> [!WARNING]
> **bergfex currently blocks Home Assistant.** Since 17 November 2026, Cloudflare in front of bergfex answers requests from Home Assistant with `403 Forbidden` on all bergfex domains (`.at`, `.com`, `.de` and the language subdomains). On many connections, existing entries stop updating and new resorts cannot be added. Nothing in your setup causes this, and switching the language no longer helps. The integration will not try to get around the block. Status and details: [#57](https://github.com/timmaurice/bergfex/issues/57).
>
> **Alternative:** [SnowSure](https://github.com/timmaurice/snowsure) uses SnowSure.ai's official API and is in the default catalog. It covers 614 resorts, 40 of them in Austria and 6 in Germany. It is a separate integration with its own entities, not a drop-in replacement.

[![Marketplace / HACS](https://img.shields.io/badge/Marketplace%20%2F%20HACS-Default-41BDF5.svg?style=flat-square)](https://hacs.xyz/docs/marketplace/)
![GitHub release (latest by date)](https://img.shields.io/github/v/release/timmaurice/bergfex?style=flat-square)
[![GH-downloads](https://img.shields.io/github/downloads/timmaurice/bergfex/total?style=flat-square)](https://github.com/timmaurice/bergfex/releases)
[![GH-last-commit](https://img.shields.io/github/last-commit/timmaurice/bergfex.svg?style=flat-square)](https://github.com/timmaurice/bergfex/commits/master)
[![GH-code-size](https://img.shields.io/github/languages/code-size/timmaurice/bergfex.svg?style=flat-square)](https://github.com/timmaurice/bergfex)
![GitHub](https://img.shields.io/github/license/timmaurice/bergfex?style=flat-square)

This custom integration for Home Assistant fetches snow reports and ski resort data directly from [Bergfex](https://www.bergfex.com). Since Bergfex does not provide a public API, this component scrapes the data from their website. It includes a bundled Lovelace card for visualising resort conditions at a glance.

> [!NOTE]
> **Not affiliated with bergfex.** This is an independent community project. It is not made, endorsed or supported by bergfex GmbH. All snow reports, forecasts and images belong to [bergfex](https://www.bergfex.com) and are credited to them: every entity carries the attribution "Data provided by bergfex", and the card and device pages link to each resort's bergfex page. "bergfex" is a name of bergfex GmbH, used here only to say where the data comes from.

<img src="https://raw.githubusercontent.com/timmaurice/bergfex/main/image.png" alt="Card Screenshot" />

## Features

### Integration

- **Multi-language Support**: Use Bergfex in your preferred language. Now supporting **18 languages** with full keyword parsing and translation for sensor data.
- **Localized Setup**: The configuration flow is translated into **major languages** (German, English, French, Italian, Spanish, Dutch, Polish, Danish).
- **Dynamic Domain Mapping**: Automatically uses the correct Bergfex domain (e.g., .at, .com, .fr, .it) based on your language selection.
- **Enhanced Localization**: Data values (like "Powder", "Open", "Moderate") are automatically translated into your selected language.
- **Multi-Country Support**: Select ski areas from various European countries including Austria, Germany, Switzerland, Italy, France, Slovenia, Czech Republic, Poland, and Slovakia.
- **Webhook Support**: Send data to external displays via webhooks.
- **Efficient Polling**: Fetches data for an entire region/country efficiently, shared across all sensors.
- **Device per Ski Area**: Creates a dedicated device in Home Assistant for each monitored ski area.
- **Detailed Sensors**: Provides comprehensive sensors for snow depths, lift status, slope conditions, and avalanche warnings.
- **Reconfigure**: Switch an existing ski area to another language without removing it; its entities, history and device stay as they are (see [Reconfigure](#reconfigure)).
- **Diagnostics**: A ski area's entry offers **Download diagnostics** (**Settings** → **Devices & Services** → **Bergfex Snow Report** → ⋮), with its settings, the state of the last poll and a summary of the parsed data - attach it to a bug report. The webhook URL is redacted.

### Lovelace Card

- Table-like layout for easy comparison between resorts.
- Automatically detects resort type and shows appropriate information (snow/lifts/slopes for ski resorts, tracks/conditions for cross-country areas).
- Show/hide resort details like snow depth, lifts, slopes, track lengths, and last update time.
- Option to hide resorts that are currently closed.
- Status badge color changes based on whether the resort is open or closed.
- Optional 24h trend indicators (↗️/↘️) for snow depths, lift/slope counts, and track lengths.
- Sort resorts by various criteria (snow depth, open lifts, track lengths, etc.).
- Fully customizable through the visual editor.

## Installation

### Marketplace or HACS (Recommended)

This integration is in the default catalog. From Home Assistant 2026.11, find it under **Settings** → **Marketplace**; on earlier versions, in the [Home Assistant Community Store (HACS)](https://hacs.xyz/). The button opens it in whichever of the two your Home Assistant has:

<a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=timmaurice&repository=bergfex&category=integration" target="_blank" rel="noreferrer noopener"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open this repository in the Marketplace or HACS of your Home Assistant instance." /></a>

After installing from HACS, restart Home Assistant. The Marketplace sets up a new integration without a restart.

<details>
<summary>Manual Installation</summary>

1.  Using the tool of your choice, copy the `bergfex` folder from `custom_components` in this repository into your Home Assistant's `custom_components` directory.
2.  Restart Home Assistant.

</details>

The Bergfex card is bundled with this integration and registered automatically — no separate installation needed.

### Migrating from the standalone Bergfex Card

Up to version 2.x the card lived in its own repository, [timmaurice/lovelace-bergfex-card](https://github.com/timmaurice/lovelace-bergfex-card). From 3.0.0 it ships with the integration, so that repository is no longer needed. If you have it installed:

1.  Update the integration to 3.0.0 and restart Home Assistant.
2.  Uninstall **Bergfex Card**: under **Settings** → **Marketplace** from Home Assistant 2026.11, or under **HACS** → **Frontend** before.
3.  Reload your browser with a cache-bypassing refresh (<kbd>Ctrl</kbd>/<kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>R</kbd>).

**Your dashboard configuration does not change.** The card type is still `custom:bergfex-card` and every option keeps its meaning, so your existing YAML and any cards placed through the UI keep working.

Two things happen on their own, so you do not need to touch them:

- The stale Lovelace resource pointing at `/hacsfiles/lovelace-bergfex-card/bergfex-card.js` (or a hand-added `/local/bergfex-card.js`) is removed on startup.
- A repair notice appears under **Settings** → **System** → **Repairs** reminding you to uninstall the old card, because removing the resource does not uninstall the files.

Until you complete step 2 both copies define the same `bergfex-card` element. Whichever loads second stays inactive and logs a warning to the browser console — the card keeps working, but you may be looking at the older version.

If your Lovelace runs in YAML mode, add the card's resource yourself and remove the old `lovelace-bergfex-card` entry; see [The card does not show up](#faq).

## Configuration

Configuration is done entirely through the Home Assistant UI.

1.  Go to **Settings** -> **Devices & Services**.
2.  Click **Add Integration** and search for "Bergfex Snow Report".
3.  **Step 1: Select Language**: Choose your preferred language. This will determine the Bergfex domain used (e.g., English -> bergfex.com, French -> bergfex.fr).
4.  **Step 2: Select Report Type**: Alpine Ski-Resort or Cross-Country Skiing Area.
5.  **Step 3: Select Country**: Select the country where your desired area is located.
6.  **Step 4: Select Ski Area**: Choose an area from the list.
    - **Manual Entry**: If your desired area is not in the list, you can manually enter its URL path (e.g., `nebelhorn-oberstdorf` or `lelex-crozet`) in the "Manual URL Path" field. See [My resort is not in the list](#faq).
7.  Click **Submit**.

A new device will be created for the ski area, containing all the sensors listed below. You can repeat this process to add multiple ski areas.

### Reconfigure

To read an existing ski area in another language, open **Settings** → **Devices & Services** → **Bergfex Snow Report**, choose ⋮ next to the area and then **Reconfigure**, and pick the new language. The language also selects the Bergfex domain (e.g. English → bergfex.com), so the area's page is loaded from the new domain first; if that fails, the entry is left as it was and the form says so. Otherwise the entry reloads in the new language.

Nothing else about the area changes: a resort's path is the same on every Bergfex domain, and it is what the entry, its entities and its device are identified by. Entity IDs, history, dashboards and automations keep working. The device name follows the name Bergfex prints on the page, so it may change with the language unless you renamed the device yourself.

To monitor a different resort, add it as a new entry.

### Options

**Configure** on an entry sets the update interval (15 to 1440 minutes, default 30). Bergfex may block IP addresses that poll too often. The language used to be offered here too; it is now changed through **Reconfigure**.

## Lovelace Card

Add the card to your dashboard via the GUI editor, or YAML:

```yaml
type: custom:bergfex-card
title: Ski Resorts & Cross-Country Areas
hide_closed_resorts: true
show_snow: true
show_lifts_slopes: true
show_trails: true
show_conditions: true
sort_by: mountain
resorts:
  - device: 2bf48bbf7b0c6a5d40ac7c0dfa2c4178 # Replace with your ski resort device ID
    name: My Favorite Ski Resort
  - device: abc123def456ghi789 # Replace with your cross-country area device ID
    name: Local Cross-Country Trails
```

### Card Configuration

| Name                      | Type                    | Default      | Description                                                                                                       |
| ------------------------- | ----------------------- | ------------ | ----------------------------------------------------------------------------------------------------------------- |
| `type`                    | string                  | **Required** | `custom:bergfex-card`                                                                                             |
| `title`                   | string                  | `(none)`     | The title of the card.                                                                                            |
| `resorts`                 | list (string or object) | **Required** | A list of device IDs. To set a custom name, use an object: `{ device: '...', name: '...' }`.                      |
| `show_snow`               | boolean                 | `true`       | Show snow depth information (mountain, valley, new) for ski resorts.                                              |
| `show_lifts_slopes`       | boolean                 | `true`       | Show lift and slope statistics for ski resorts.                                                                   |
| `show_trails`             | boolean                 | `true`       | Show classical and skating track lengths for cross-country areas.                                                 |
| `show_conditions`         | boolean                 | `true`       | Show conditions section (snow/slope/track conditions, avalanche warning, operation status).                       |
| `conditions_default_open` | boolean                 | `false`      | Show the conditions section expanded rather than collapsed.                                                       |
| `show_forecast`           | boolean                 | `false`      | Show snow forecast carousel with daily and summary views.                                                         |
| `forecast_default_open`   | boolean                 | `false`      | Show the snow forecast expanded rather than collapsed.                                                            |
| `show_last_updated`       | boolean                 | `true`       | Show the last updated timestamp.                                                                                  |
| `show_trend`              | boolean                 | `false`      | Show 24h trend indicators for numeric values (Snow, Lifts, Slopes, Tracks).                                       |
| `show_link`               | boolean                 | `true`       | Show a link to the Bergfex detail page for the resort.                                                            |
| `hide_closed_resorts`     | boolean                 | `false`      | Hide resorts that are between seasons. Resorts in summer operation stay visible, since they are not closed.       |
| `sort_by`                 | string                  | `(none)`     | Sort resorts by a specific value. Options: `mountain`, `valley`, `new`, `lift`, `classical`, `skating`, `update`. |

### Resort Object Parameters

| Name     | Type   | Required     | Description                                         |
| -------- | ------ | ------------ | --------------------------------------------------- |
| `device` | string | **Required** | The device ID of the Bergfex resort.                |
| `name`   | string | `(none)`     | A custom name to overwrite the default resort name. |

### Cross-country sensors

The card recognises cross-country trail sensors and reads totals from the sensor attributes.

- Preferred sensor names:
  - `_classical_trails_open` — open classical trail length (km)
  - `_skating_trails_open` — open skating trail length (km)
- The card reads the `total` attribute on the open sensor (e.g., `attributes.total`).
- Units: `km` is assumed; the card will display the `unit_of_measurement` attribute when available.

### Card Localization

The visual editor is available in the following languages: Danish, Dutch, English, French, German, Italian, Polish, Spanish.

<details>
<summary>Contributing Translations</summary>

1.  Fork the repository on GitHub.
2.  In `frontend/src/translation/`, copy `en.json` and rename it to your language code (e.g., `fr.json` for French).
3.  Translate all the values in the new file.
4.  Import the new file in `frontend/src/localize.ts` and add it to the `translations` array.
5.  Submit a pull request with your changes.

</details>

## Created Sensors

For each configured ski area, the following sensors will be created:

| Sensor                    | Description                                   | Attributes                                                                                                                                                                                                                                                                                              | Example Value         |
| :------------------------ | :-------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :-------------------- |
| **Status**                | The current operational status of the resort. | `link`, `price`, `operation_status`, `operating_hours_start`, `operating_hours_end`, `winter_season_start`, `winter_season_end`, `winter_operating_hours_start`, `winter_operating_hours_end`, `summer_season_start`, `summer_season_end`, `summer_operating_hours_start`, `summer_operating_hours_end` | `Open`                |
| **Snow Valley**           | Snow depth in the valley, in cm.              | `elevation`                                                                                                                                                                                                                                                                                             | `35`                  |
| **Snow Mountain**         | Snow depth on the mountain, in cm.            | `elevation`                                                                                                                                                                                                                                                                                             | `110`                 |
| **New Snow**              | Fresh snow in the last 24h, in cm.            |                                                                                                                                                                                                                                                                                                         | `15`                  |
| **Snow Condition**        | Condition of the snow.                        |                                                                                                                                                                                                                                                                                                         | `Pulver`              |
| **Last Snowfall**         | Date of the last snowfall.                    |                                                                                                                                                                                                                                                                                                         | `28.11.`              |
| **Avalanche Warning**     | Current avalanche warning level.              |                                                                                                                                                                                                                                                                                                         | `2 - mäßig`           |
| **Lifts Open**            | The number of currently open lifts.           | `total`                                                                                                                                                                                                                                                                                                 | `14` (total: `26`)    |
| **Slopes Open (km)**      | Kilometers of open slopes.                    | `total`                                                                                                                                                                                                                                                                                                 | `45.5` (total: `60`)  |
| **Slopes Open**           | Number of open slopes.                        | `open_pistes`, `total`                                                                                                                                                                                                                                                                                  | `20` (total: `30`)    |
| **Slope Condition**       | Condition of the slopes.                      |                                                                                                                                                                                                                                                                                                         | `gut`                 |
| **Classical Trails Open** | Kilometers of open classical trails.          | `total`                                                                                                                                                                                                                                                                                                 | `30` (total: `50`)    |
| **Classical Condition**   | Condition of the classical trails.            |                                                                                                                                                                                                                                                                                                         | `gespurt (sehr gut)`  |
| **Skating Trails Open**   | Kilometers of open skating trails.            | `total`                                                                                                                                                                                                                                                                                                 | `25` (total: `40`)    |
| **Skating Condition**     | Condition of the skating trails.              |                                                                                                                                                                                                                                                                                                         | `gespurt (sehr gut)`  |
| **Operation Status**      | The current operational status of the trails. |                                                                                                                                                                                                                                                                                                         | `täglich`             |
| **Last Update**           | The timestamp of the last data report.        |                                                                                                                                                                                                                                                                                                         | `2024-10-28 21:54:24` |

## Image Entities

In addition to sensors, the integration provides image entities for snow forecasts. These can be displayed in dashboards using the Picture Entity card or similar.

| Entity                       | Description                                        |
| ---------------------------- | -------------------------------------------------- |
| **Snow Forecast Day 0-5**    | Daily snow forecast maps for the next 6 days.      |
| **Snow Forecast Summary Xh** | Summary forecast maps (48h, 72h, 96h, 120h, 144h). |

> **Note on `open_pistes`**: The `open_pistes` attribute on the Slopes Open sensor is a list of objects containing detailed information about each open or partially open slope. Each object includes the `name`, `number`, `length`, and `difficulty` (with an `id` and localized `description`).

## FAQ

<details>
<summary>My resort is not in the list</summary>

The list only holds areas that currently publish a snow report, so before the season starts most resorts are missing from it. Enter the resort's URL path in the "Manual URL Path" field instead. Copy it from the resort's page on Bergfex: the full URL works, and so does the path alone (e.g. `/soell/schneebericht/` or just `soell`).

</details>

<details>
<summary>Why can't I add SkiWelt (or another linked ski area) as one entry?</summary>

Some large ski areas, such as SkiWelt Wilder Kaiser - Brixental, have no page of their own on Bergfex. Bergfex lists their parts as separate resorts instead (SkiWelt / Söll, SkiWelt / Ellmau, …), so they appear that way in the list, and the integration cannot combine them into one entry. One part is usually enough: the total lift count and slope length on its page cover the whole ski area, while snow depths and season dates are the part's own. Pick the part whose snow depths matter most to you.

</details>

<details>
<summary>Setup fails, or a repair says "bergfex is refusing requests to www.bergfex.de"</summary>

Bergfex sometimes refuses requests from Home Assistant, which reaches it without a browser. When that keeps happening, a repair appears under **Settings** → **System** → **Repairs** and the affected entries stop updating. It is not a fault in the integration: the request never reaches the page.

So far this has only affected www.bergfex.de, which serves the entries set to German. The other language domains serve the same resorts, so switch the entry to another language with [Reconfigure](#reconfigure); English keeps the readings legible. The entities and their history are kept. The repair clears itself as soon as one request gets through.

Keep the update interval at its default of 30 minutes or longer (see [Options](#options)): Bergfex may block addresses that poll too often.

</details>

<details>
<summary>Why do some sensors show "unknown"?</summary>

Where Bergfex has no reading, it prints a phrase such as "keine Meldung" or "no information" instead of a value. This happens most often outside the season. The integration turns that phrase into `unknown`, and the card greys the value out, rather than showing the phrase as if it were a snow or slope condition.

</details>

<details>
<summary>Why isn't Last Update on my dashboard?</summary>

**Last Update** is a diagnostic entity. It tells you how fresh bergfex's report is, not what the conditions are, so Home Assistant lists it under _Diagnostic_ on the device page and leaves it off auto-generated dashboards. Its entity_id is unchanged, it can still be added to any dashboard by hand, and the bundled card still shows it. Every other sensor, the avalanche warning included, and the forecast images are regular entities.

</details>

<details>
<summary>The card does not show up (Lovelace in YAML mode)</summary>

The integration registers the card's resource automatically, but only when Lovelace runs in storage mode. In YAML mode it logs a warning and you add the resource yourself:

```yaml
lovelace:
  resources:
    - url: /bergfex_frontend/bergfex-card.js
      type: module
```

If you used the standalone Bergfex Card before, remove its `lovelace-bergfex-card` entry at the same time.

</details>

## Development

### Frontend (Lovelace Card)

The Node version is pinned in `.nvmrc`; `nvm use` picks it up.

```bash
# Install dependencies
npm ci

# Build the card (output: custom_components/bergfex/bergfex-card.js)
npm run build

# Run tests
npm run test

# Lint and formatting
npm run lint
npm run check-format
npm run format

# Rebuild on change
npm run watch

# Build and verify the HACS archive, as the release workflow does
npm run build:release
node scripts/build-release-zip.mjs --dry-run   # inspect without writing
```

### Backend (Python integration)

```bash
PYTHONPATH=. pytest tests
```

### Local Docker Testing

```bash
docker compose up -d
docker restart ha-bergfex-test   # after editing Python files
docker compose down
```

## Contributions

Contributions are welcome! If you find a bug or have a feature request, please open an issue on the GitHub repository.

For the repository layout, local setup and the conventions behind them, see [CONTRIBUTING.md](CONTRIBUTING.md).

---

For further assistance or to [report issues](https://github.com/timmaurice/bergfex/issues), please visit the [GitHub repository](https://github.com/timmaurice/bergfex).

## ☕ Support My Work

[<img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" height="30" />](https://www.buymeacoffee.com/timmaurice)
