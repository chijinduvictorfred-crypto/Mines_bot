import random
import asyncio
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont
from telegram import Bot
from telegram.constants import ParseMode

BOT_TOKEN = "9094109069:AAEUAs3-6S0FaUb6HdF4VS6KDtQIHCIX7Sk"
CHAT_ID = "8959395682"

BG_COLOR = (10, 18, 38)
TILE_COLOR = (0, 160, 170)
TILE_DARK = (0, 120, 130)
STAR_COLOR = (255, 140, 0)

def create_mines_image(entry_time_str):
    W, H = 800, 950
    img = Image.new('RGB', (W, H), BG_COLOR)
    draw = ImageDraw.Draw(img)
    try:
        font_big = ImageFont.truetype("arial.ttf", 42)
        font_small = ImageFont.truetype("arial.ttf", 28)
    except:
        font_big = ImageFont.load_default()
        font_small = ImageFont.load_default()
    draw.text((W//2, 70), "ENTRY TIME", fill="white", font=font_small, anchor="mm")
    draw.text((W//2, 120), entry_time_str, fill="white", font=font_big, anchor="mm")
    draw.text((W//2, 175), "MINES: 3  |  OPEN 4 TILES", fill=(255, 200, 100), font=font_small, anchor="mm")
    grid_size = 5
    tile_size = 120
    gap = 12
    start_x = (W - (grid_size * tile_size + (grid_size-1)*gap)) // 2
    start_y = 220
    all_positions = [(r, c) for r in range(5) for c in range(5)]
    star_positions = random.sample(all_positions, 4)
    for r in range(5):
        for c in range(5):
            x = start_x + c * (tile_size + gap)
            y = start_y + r * (tile_size + gap)
            draw.rounded_rectangle([x, y, x+tile_size, y+tile_size], radius=18, fill=TILE_COLOR, outline=TILE_DARK, width=2)
            draw.rounded_rectangle([x+8, y+8, x+tile_size-8, y+35], radius=12, fill=(0, 190, 200))
            if (r, c) in star_positions:
                cx, cy = x + tile_size//2, y + tile_size//2
                draw_star(draw, cx, cy, 45, STAR_COLOR)
    return img

def draw_star(draw, cx, cy, size, color):
    import math
    points = []
    for i in range(10):
        angle = math.pi/2 + i * math.pi/5
        r = size if i % 2 == 0 else size * 0.45
        x = cx + r * math.cos(angle)
        y = cy - r * math.sin(angle)
        points.append((x, y))
    draw.polygon(points, fill=color)
    draw.ellipse([cx-8, cy-8, cx+8, cy+8], fill="white")

async def send_signal(bot):
    now = datetime.now()
    entry = now + timedelta(minutes=5)
    entry_str = entry.strftime("%I:%M %p")
    img = create_mines_image(entry_str)
    img.save("signal.png")
    caption = f"""💎 *MINES SIGNAL* 💎

⏰ *ENTRY TIME:* {entry_str}
💣 *Mines:* 3
🎯 *Open:* 4 Tiles

⚠️ Enter exactly at entry time!
Good luck 🍀"""
    with open("signal.png", "rb") as photo:
        await bot.send_photo(chat_id=CHAT_ID, photo=photo, caption=caption, parse_mode=ParseMode.MARKDOWN)

async def main():
    bot = Bot(token=BOT_TOKEN)
    print("Bot started... sending every 5 minutes")
    while True:
        try:
            await send_signal(bot)
            print(f"Sent signal at {datetime.now()}")
        except Exception as e:
            print(f"Error: {e}")
        await asyncio.sleep(300)

if name == "main":
    asyncio.run(main())
