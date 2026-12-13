"""
J.A.R.V.I.S. OS — Graphical First-Time Setup Wizard (Pygame HUD)
Launches automatically on first boot when user_config.json is missing.
Supports physical keyboards, touchscreens, and pasting URLs (Ctrl+V).
"""

import sys
import pygame
import config

# Setup steps shown to the buyer on screen
SETUP_STEPS = [
    {
        "key": "user_name",
        "title": "OPERATOR IDENTIFICATION",
        "subtitle": "How should J.A.R.V.I.S. address you?",
        "placeholder": "e.g., Henry, Tony, Commander...",
        "default": "Sir",
        "type": "text"
    },
    {
        "key": "city",
        "title": "GEOLOCATION & TELEMETRY",
        "subtitle": "Enter your city for live local weather & radar:",
        "placeholder": "e.g., Chicago, IL or London, UK",
        "default": "New York, NY",
        "type": "text"
    },
    {
        "key": "temp_unit",
        "title": "TEMPERATURE SCALE",
        "subtitle": "Select preferred meteorological units:",
        "options": [("FAHRENHEIT (°F)", "fahrenheit"), ("CELSIUS (°C)", "celsius")],
        "default": "fahrenheit",
        "type": "toggle"
    },
    {
        "key": "ollama_host",
        "title": "NEURAL COMPUTE HOST (OLLAMA)",
        "subtitle": "Enter your AI server IP address (or 'localhost'):",
        "placeholder": "e.g., 192.168.1.50",
        "default": "localhost",
        "type": "text"
    },
    {
        "key": "ollama_model",
        "title": "LANGUAGE MODEL SELECTION",
        "subtitle": "Choose your installed Ollama model:",
        "options": [
            ("LLAMA 3.2 (1B — FAST)", "llama3.2:1b"),
            ("QWEN 2.5 (1.5B — SMART)", "qwen2.5:1.5b"),
            ("LLAMA 3.2 (3B — 8GB+ PI)", "llama3.2")
        ],
        "default": "llama3.2:1b",
        "type": "toggle"
    },
    {
        "key": "icloud_ics_url",
        "title": "ICLOUD CALENDAR SYNC (OPTIONAL)",
        "subtitle": "Paste public iCloud .ics link (Ctrl+V) or leave blank to skip:",
        "placeholder": "https://icloud.com...",
        "default": "",
        "type": "text"
    },
    {
        "key": "airplay_name",
        "title": "APPLE MUSIC & AIRPLAY RECEIVER",
        "subtitle": "Name this device on your iPhone/Mac AirPlay menu:",
        "placeholder": "JARVIS Desk",
        "default": "JARVIS Desk",
        "type": "text"
    },
    {
        "key": "favorite_podcasts",
        "title": "APPLE PODCASTS QUICK-LOAD",
        "subtitle": "Enter favorite shows separated by commas:",
        "placeholder": "Accidental Tech Podcast, The Daily",
        "default": "Accidental Tech Podcast, The Daily",
        "type": "text"
    }
]


def draw_hud_frame(screen, width, height, step_idx, total_steps):
    """Draws glowing JARVIS corner brackets and top progress bar."""
    screen.fill(config.COLOR_BG)

    # Outer subtle border
    margin = 18
    pygame.draw.rect(
        screen, config.COLOR_SECONDARY,
        (margin, margin, width - margin * 2, height - margin * 2), 1
    )

    # Glowing corner brackets
    b_len = 28
    c = config.COLOR_PRIMARY
    # Top-left
    pygame.draw.line(screen, c, (margin, margin), (margin + b_len, margin), 3)
    pygame.draw.line(screen, c, (margin, margin), (margin, margin + b_len), 3)
    # Top-right
    pygame.draw.line(screen, c, (width - margin, margin), (width - margin - b_len, margin), 3)
    pygame.draw.line(screen, c, (width - margin, margin), (width - margin, margin + b_len), 3)
    # Bottom-left
    pygame.draw.line(screen, c, (margin, height - margin), (margin + b_len, height - margin), 3)
    pygame.draw.line(screen, c, (margin, height - margin), (margin, height - margin - b_len), 3)
    # Bottom-right
    pygame.draw.line(screen, c, (width - margin, height - margin), (width - margin - b_len, height - margin), 3)
    pygame.draw.line(screen, c, (width - margin, height - margin), (width - margin, height - margin - b_len), 3)

    # Segmented progress bar across the top
    bar_x = 45
    bar_y = 36
    bar_w = width - 90
    seg_gap = 6
    seg_w = (bar_w - (seg_gap * (total_steps - 1))) / total_steps

    for i in range(total_steps):
        color = config.COLOR_PRIMARY if i <= step_idx else (20, 45, 65)
        pygame.draw.rect(screen, color, (bar_x + i * (seg_w + seg_gap), bar_y, seg_w, 6))


def run_gui_wizard():
    pygame.init()
    pygame.scrap.init()  # Enables Ctrl+V clipboard pasting

    flags = pygame.FULLSCREEN if config.FULLSCREEN else 0
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT), flags)
    pygame.display.set_caption("J.A.R.V.I.S. — System Initialization")
    clock = pygame.time.Clock()

    # Fonts (uses clean built-in monospace/sans fallback so no external .ttf is required)
    font_tag = pygame.font.SysFont("dejavusansmono", 15, bold=True)
    font_title = pygame.font.SysFont("dejavusans", 28, bold=True)
    font_sub = pygame.font.SysFont("dejavusans", 18)
    font_input = pygame.font.SysFont("dejavusansmono", 22)
    font_btn = pygame.font.SysFont("dejavusans", 18, bold=True)

    step_idx = 0
    answers = {s["key"]: s["default"] for s in SETUP_STEPS}
    current_text = str(answers[SETUP_STEPS[0]["key"]])
    cursor_timer = 0
    status_msg = ""

    while True:
        step = SETUP_STEPS[step_idx]
        w, h = config.SCREEN_WIDTH, config.SCREEN_HEIGHT

        # Define interactive button rectangles
        next_btn = pygame.Rect(w - 210, h - 85, 160, 44)
        back_btn = pygame.Rect(50, h - 85, 130, 44)
        option_rects = []

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Keyboard Input
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                # Handle Ctrl+V paste (great for long iCloud .ics URLs)
                if event.key == pygame.K_v and (event.mod & pygame.KMOD_CTRL):
                    if step["type"] == "text":
                        pasted = pygame.scrap.get(pygame.SCRAP_TEXT)
                        if pasted:
                            clean_paste = pasted.decode("utf-8", errors="ignore").strip("\x00\r\n ")
                            current_text += clean_paste

                elif event.key == pygame.K_RETURN:
                    # Save current step and advance
                    if step["type"] == "text":
                        answers[step["key"]] = current_text.strip() or step["default"]
                    if step_idx < len(SETUP_STEPS) - 1:
                        step_idx += 1
                        next_step = SETUP_STEPS[step_idx]
                        current_text = str(answers[next_step["key"]])
                    else:
                        status_msg = "CALIBRATING GEOLOCATION & INITIALIZING SYSTEM..."

                elif event.key == pygame.K_BACKSPACE and step["type"] == "text":
                    current_text = current_text[:-1]

                elif step["type"] == "text" and event.unicode.isprintable():
                    current_text += event.unicode

            # Mouse / Touchscreen Clicks
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                # Back button
                if step_idx > 0 and back_btn.collidepoint(pos):
                    if step["type"] == "text":
                        answers[step["key"]] = current_text.strip()
                    step_idx -= 1
                    current_text = str(answers[SETUP_STEPS[step_idx]["key"]])

                # Next / Finish button
                elif next_btn.collidepoint(pos):
                    if step["type"] == "text":
                        answers[step["key"]] = current_text.strip() or step["default"]
                    if step_idx < len(SETUP_STEPS) - 1:
                        step_idx += 1
                        current_text = str(answers[SETUP_STEPS[step_idx]["key"]])
                    else:
                        status_msg = "CALIBRATING GEOLOCATION & INITIALIZING SYSTEM..."

                # Toggle option buttons
                elif step["type"] == "toggle":
                    for rect, val in option_rects:
                        if rect.collidepoint(pos):
                            answers[step["key"]] = val

        # Render Frame
        draw_hud_frame(screen, w, h, step_idx, len(SETUP_STEPS))

        # Header Tag
        tag_surf = font_tag.render(
            f"SYSTEM INITIALIZATION // MODULE 0{step_idx + 1} OF 0{len(SETUP_STEPS)}",
            True, config.COLOR_PRIMARY
        )
        screen.blit(tag_surf, (50, 62))

        # Step Title & Subtitle
        title_surf = font_title.render(step["title"], True, config.COLOR_TEXT)
        screen.blit(title_surf, (50, 95))

        sub_surf = font_sub.render(step["subtitle"], True, (160, 200, 220))
        screen.blit(sub_surf, (50, 138))

        # Render Text Input Box OR Toggle Buttons
        if step["type"] == "text":
            box_rect = pygame.Rect(50, 195, w - 100, 58)
            pygame.draw.rect(screen, (14, 24, 38), box_rect, border_radius=6)
            pygame.draw.rect(screen, config.COLOR_PRIMARY, box_rect, 2, border_radius=6)

            cursor_timer = (cursor_timer + 1) % 30
            cursor = "|" if cursor_timer < 15 else ""

            if current_text:
                # Scroll text horizontally if URL is very long
                display_str = current_text[-48:] + cursor
                txt_surf = font_input.render(display_str, True, config.COLOR_TEXT)
            else:
                txt_surf = font_input.render(step["placeholder"], True, (70, 100, 120))

            screen.blit(txt_surf, (box_rect.x + 16, box_rect.y + 15))

        elif step["type"] == "toggle":
            options = step["options"]
            btn_w = (w - 100 - (20 * (len(options) - 1))) // len(options)
            for idx, (label, val) in enumerate(options):
                rect = pygame.Rect(50 + idx * (btn_w + 20), 195, btn_w, 64)
                option_rects.append((rect, val))
                is_selected = (answers[step["key"]] == val)
                fill_col = (0, 80, 115) if is_selected else (14, 24, 38)
                border_col = config.COLOR_PRIMARY if is_selected else config.COLOR_SECONDARY
                pygame.draw.rect(screen, fill_col, rect, border_radius=6)
                pygame.draw.rect(screen, border_col, rect, 2, border_radius=6)
                lbl_surf = font_btn.render(label, True, config.COLOR_TEXT)
                lbl_rect = lbl_surf.get_rect(center=rect.center)
                screen.blit(lbl_surf, lbl_rect)

        # Bottom Navigation Buttons
        if step_idx > 0:
            pygame.draw.rect(screen, (16, 30, 46), back_btn, border_radius=6)
            pygame.draw.rect(screen, config.COLOR_SECONDARY, back_btn, 2, border_radius=6)
            b_txt = font_btn.render("< BACK", True, config.COLOR_TEXT)
            screen.blit(b_txt, b_txt.get_rect(center=back_btn.center))

        is_last = (step_idx == len(SETUP_STEPS) - 1)
        pygame.draw.rect(screen, (0, 110, 150), next_btn, border_radius=6)
        pygame.draw.rect(screen, config.COLOR_PRIMARY, next_btn, 2, border_radius=6)
        n_label = "LAUNCH HUD >" if is_last else "NEXT >"
        n_txt = font_btn.render(n_label, True, config.COLOR_TEXT)
        screen.blit(n_txt, n_txt.get_rect(center=next_btn.center))

        pygame.display.flip()

        # Save settings and exit the wizard once the final step is submitted.
        if status_msg:
            raw_host = answers["ollama_host"].strip()
            if not raw_host.startswith(("http://", "https://")):
                host = raw_host.rstrip("/")
                if ":" not in host:
                    host = f"{host}:11434"
                raw_host = f"http://{host}"
            else:
                raw_host = raw_host.rstrip("/")

            ics = answers["icloud_ics_url"].strip()
            if ics.startswith("webcal://"):
                ics = ics.replace("webcal://", "https://", 1)

            lat, lon = config.geocode_city(answers["city"])
            podcasts = [
                podcast.strip()
                for podcast in answers["favorite_podcasts"].split(",")
                if podcast.strip()
            ]
            config.save_config({
                "user_name": answers["user_name"].strip() or "Sir",
                "city": answers["city"].strip() or "New York, NY",
                "lat": lat,
                "lon": lon,
                "temp_unit": answers["temp_unit"],
                "ollama_host": raw_host,
                "ollama_model": answers["ollama_model"],
                "icloud_ics_url": ics,
                "airplay_name": answers["airplay_name"].strip() or "JARVIS Desk",
                "favorite_podcasts": podcasts,
            })
            # Reload active config in memory so the HUD gets fresh values immediately.
            config.SETTINGS.clear()
            config.SETTINGS.update(config.load_config())
            return

        clock.tick(config.FPS)


if __name__ == "__main__":
    run_gui_wizard()