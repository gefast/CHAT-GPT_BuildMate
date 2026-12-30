#!/usr/bin/env python3
"""Apply smooth, pixel-based scrolling to the BuildMate 0.5.3 catalogue."""
from pathlib import Path
import sys

project = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("project")
source = project / "src/client/java/ru/buildmate/client/BuildMateCatalogScreen.java"
if not source.is_file():
    raise SystemExit(f"BuildMateCatalogScreen.java not found under {project}")
text = source.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global text
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one matching block, found {count}")
    text = text.replace(old, new, 1)

replace_once(
    "   private int firstVisibleRow;\n",
    "   private float scrollOffsetPx;\n"
    "   private float scrollTargetPx;\n"
    "   private long lastScrollNanos = System.nanoTime();\n"
    "   private int lastPreviewRow = -1;\n",
    "scroll fields"
)
replace_once(
    "   private int visibleRows() { return Math.max(1, (this.contentHeight() + CARD_GAP) / (CARD_HEIGHT + CARD_GAP)); }\n"
    "   private int maxFirstRow() {\n"
    "      int rows = (this.entries.size() + this.columns() - 1) / this.columns();\n"
    "      return Math.max(0, rows - this.visibleRows());\n"
    "   }\n",
    "   private int totalRows() {\n"
    "      return (this.entries.size() + this.columns() - 1) / this.columns();\n"
    "   }\n"
    "   private int viewportHeight() { return Math.max(1, this.contentHeight() - 10); }\n"
    "   private float maxScrollOffsetPx() {\n"
    "      int rows = this.totalRows();\n"
    "      float content = rows <= 0 ? 0.0F : rows * (float)CARD_HEIGHT + (rows - 1) * (float)CARD_GAP;\n"
    "      return Math.max(0.0F, content - this.viewportHeight());\n"
    "   }\n"
    "   private void resetScroll() {\n"
    "      this.scrollOffsetPx = 0.0F;\n"
    "      this.scrollTargetPx = 0.0F;\n"
    "      this.lastPreviewRow = -1;\n"
    "   }\n",
    "scroll metrics"
)
text = text.replace("          this.firstVisibleRow = 0;\n", "          this.resetScroll();\n")
text = text.replace("         this.firstVisibleRow = 0;\n", "         this.resetScroll();\n")
replace_once(
    "      if (resetPage) this.page = 1;\n",
    "      if (resetPage) {\n"
    "         this.page = 1;\n"
    "         this.resetScroll();\n"
    "      }\n",
    "search reset"
)
replace_once(
    "               this.firstVisibleRow = Math.min(this.firstVisibleRow, this.maxFirstRow());\n",
    "               this.scrollOffsetPx = Math.min(this.scrollOffsetPx, this.maxScrollOffsetPx());\n"
    "               this.scrollTargetPx = Math.min(this.scrollTargetPx, this.maxScrollOffsetPx());\n"
    "               this.cards = this.calculateCards();\n",
    "page clamp"
)
replace_once(
    "      this.cards = this.calculateCards();\n"
    "      for (Card card : this.cards) {\n"
    "         if (previewKey(card.entry()).equals(this.activeDownloadId)) continue;\n"
    "         this.add(BmButton.builder(Component.literal(\"Скачать\"), b -> this.startDownload(card.entry()))\n"
    "            .icon(BuildMateIcons.ARROW_DOWN)\n"
    "            .tooltip(Component.literal(\"Скачать в формате \" + this.downloadFormatLabel()\n"
    "               + \". BuildMate проверит файл и сохранит сведения об источнике, авторе и лицензии.\"))\n"
    "            .bounds(card.x() + card.w() - 106, card.y() + CARD_HEIGHT - 26, 96, 20).build());\n"
    "      }\n",
    "      this.cards = this.calculateCards();\n",
    "remove row-anchored download widgets"
)
old_calc = (
    "   private List<Card> calculateCards() {\n"
    "      if (this.entries.isEmpty()) return List.of();\n"
    "      int cols = this.columns();\n"
    "      int cardW = this.cardWidth();\n"
    "      int startX = this.contentLeft();\n"
    "      int startY = this.contentTop() + 5;\n"
    "      int rowOffset = this.firstVisibleRow;\n"
    "      int rowsOnScreen = this.visibleRows();\n"
    "      List<Card> visible = new ArrayList<>();\n"
    "      int first = rowOffset * cols;\n"
    "      int last = Math.min(this.entries.size(), first + rowsOnScreen * cols);\n"
    "      for (int i = first; i < last; i++) {\n"
    "         int row = (i / cols) - rowOffset;\n"
    "         int col = i % cols;\n"
    "         int x = startX + col * (cardW + CARD_GAP);\n"
    "         int y = startY + row * (CARD_HEIGHT + CARD_GAP);\n"
    "         visible.add(new Card(this.entries.get(i), x, y, cardW, CARD_HEIGHT));\n"
    "      }\n"
    "      return List.copyOf(visible);\n"
    "   }\n"
)
new_calc = (
    "   private List<Card> calculateCards() {\n"
    "      if (this.entries.isEmpty()) return List.of();\n"
    "      int cols = this.columns();\n"
    "      int cardW = this.cardWidth();\n"
    "      int startX = this.contentLeft();\n"
    "      int startY = this.contentTop() + 5;\n"
    "      int rows = this.totalRows();\n"
    "      float offset = Math.max(0.0F, Math.min(this.maxScrollOffsetPx(), this.scrollOffsetPx));\n"
    "      int step = CARD_HEIGHT + CARD_GAP;\n"
    "      int firstRow = Math.max(0, (int)Math.floor(offset / step));\n"
    "      int lastRow = Math.min(rows, (int)Math.ceil((offset + this.viewportHeight()) / step) + 1);\n"
    "      List<Card> visible = new ArrayList<>();\n"
    "      for (int row = firstRow; row < lastRow; row++) {\n"
    "         int y = startY + Math.round(row * (float)step - offset);\n"
    "         for (int col = 0; col < cols; col++) {\n"
    "            int index = row * cols + col;\n"
    "            if (index >= this.entries.size()) break;\n"
    "            int x = startX + col * (cardW + CARD_GAP);\n"
    "            visible.add(new Card(this.entries.get(index), x, y, cardW, CARD_HEIGHT));\n"
    "         }\n"
    "      }\n"
    "      return List.copyOf(visible);\n"
    "   }\n"
)
replace_once(old_calc, new_calc, "pixel-based card positions")
old_tick = (
    "   @Override\n"
    "   public void tick() {\n"
    "      super.tick();\n"
    "      if (this.searchDueAt > 0L && System.currentTimeMillis() >= this.searchDueAt) {\n"
    "         this.searchDueAt = 0L;\n"
    "         this.loadCatalog(true);\n"
    "      }\n"
    "   }\n"
)
new_tick = (
    "   private void advanceScrollAnimation() {\n"
    "      long now = System.nanoTime();\n"
    "      float elapsed = Math.max(0.0F, Math.min(0.10F, (now - this.lastScrollNanos) / 1_000_000_000.0F));\n"
    "      this.lastScrollNanos = now;\n"
    "      float difference = this.scrollTargetPx - this.scrollOffsetPx;\n"
    "      if (Math.abs(difference) <= 0.5F) return;\n"
    "      // Exponential ease-out updates at render frequency, not in whole-row wheel jumps.\n"
    "      float blend = 1.0F - (float)Math.exp(-14.0F * elapsed);\n"
    "      this.scrollOffsetPx += difference * blend;\n"
    "      if (Math.abs(this.scrollTargetPx - this.scrollOffsetPx) < 0.65F) {\n"
    "         this.scrollOffsetPx = this.scrollTargetPx;\n"
    "      }\n"
    "      this.cards = this.calculateCards();\n"
    "      int previewRow = Math.max(0, (int)(this.scrollOffsetPx / (CARD_HEIGHT + CARD_GAP)));\n"
    "      if (previewRow != this.lastPreviewRow) {\n"
    "         this.lastPreviewRow = previewRow;\n"
    "         this.requestVisiblePreviews();\n"
    "      }\n"
    "   }\n"
    "\n"
    "   @Override\n"
    "   public void tick() {\n"
    "      super.tick();\n"
    "      if (this.searchDueAt > 0L && System.currentTimeMillis() >= this.searchDueAt) {\n"
    "         this.searchDueAt = 0L;\n"
    "         this.loadCatalog(true);\n"
    "      }\n"
    "      this.advanceScrollAnimation();\n"
    "   }\n"
)
replace_once(old_tick, new_tick, "render-rate scroll animator")
replace_once(
    "   public void extractRenderState(GuiGraphicsExtractor graphics) {\n"
    "      int left = this.panelLeft();\n",
    "   public void extractRenderState(GuiGraphicsExtractor graphics) {\n"
    "      this.advanceScrollAnimation();\n"
    "      int left = this.panelLeft();\n",
    "render-rate animation hook"
)
replace_once(
    "      if (this.insideContent(x, y)) {\n"
    "         int next = this.firstVisibleRow + (scrollY < 0 ? 1 : -1);\n"
    "         this.firstVisibleRow = Math.max(0, Math.min(this.maxFirstRow(), next));\n"
    "         this.rebuildWidgets();\n"
    "         return true;\n"
    "      }\n",
    "      if (this.insideContent(x, y)) {\n"
    "         if (scrollY != 0.0D) {\n"
    "            // About half a card per wheel notch; high-resolution touchpads pass fractional deltas.\n"
    "            float wheelPixels = 96.0F;\n"
    "            float next = this.scrollTargetPx - (float)scrollY * wheelPixels;\n"
    "            this.scrollTargetPx = Math.max(0.0F, Math.min(this.maxScrollOffsetPx(), next));\n"
    "            this.lastScrollNanos = System.nanoTime();\n"
    "         }\n"
    "         return true;\n"
    "      }\n",
    "smooth wheel input"
)
replace_once(
    "      if (event.isLeftMouse() && this.insideContent(event.x(), event.y())) {\n"
    "         // The download button is drawn inside its card. Let BmScreen dispatch that\n"
    "         // button before treating the same click as a card-selection click.\n"
    "         for (Card card : this.cards) {\n"
    "            int buttonX = card.x() + card.w() - 106;\n"
    "            int buttonY = card.y() + CARD_HEIGHT - 26;\n"
    "            if (event.x() >= buttonX && event.x() < buttonX + 96\n"
    "                  && event.y() >= buttonY && event.y() < buttonY + 20) {\n"
    "               return super.mouseClicked(event, doubleClick);\n"
    "            }\n"
    "         }\n",
    "      if (event.isLeftMouse() && this.insideContent(event.x(), event.y())) {\n"
    "         for (Card card : this.cards) {\n"
    "            int buttonX = card.x() + card.w() - 106;\n"
    "            int buttonY = card.y() + CARD_HEIGHT - 26;\n"
    "            if (event.x() >= buttonX && event.x() < buttonX + 96\n"
    "                  && event.y() >= buttonY && event.y() < buttonY + 20) {\n"
    "               if (this.activeDownloadId.isBlank()) {\n"
    "                  this.startDownload(card.entry());\n"
    "                  BmScreen.clickSound();\n"
    "               }\n"
    "               return true;\n"
    "            }\n"
    "         }\n",
    "moving download button hit test"
)
replace_once(
    "      if (previewKey(entry).equals(this.activeDownloadId)) {\n"
    "         String label = this.downloadIndeterminate ? \"Скачивание…\" : \"Скачивание \" + Math.round(this.downloadFraction * 100.0F) + \"%\";\n"
    "         graphics.text(this.font, Component.literal(label), card.x() + 8, card.y() + 165, BuildMateGui.gold());\n"
    "         BuildMateGui.progressBar(graphics, card.x() + 8, card.y() + CARD_HEIGHT - 7, card.w() - 16, 3,\n"
    "            this.downloadIndeterminate ? 0.18F : this.downloadFraction, BuildMateGui.blue());\n"
    "      }\n",
    "      if (previewKey(entry).equals(this.activeDownloadId)) {\n"
    "         String label = this.downloadIndeterminate ? \"Скачивание…\" : \"Скачивание \" + Math.round(this.downloadFraction * 100.0F) + \"%\";\n"
    "         graphics.text(this.font, Component.literal(label), card.x() + 8, card.y() + 165, BuildMateGui.gold());\n"
    "         BuildMateGui.progressBar(graphics, card.x() + 8, card.y() + CARD_HEIGHT - 7, card.w() - 16, 3,\n"
    "            this.downloadIndeterminate ? 0.18F : this.downloadFraction, BuildMateGui.blue());\n"
    "      } else {\n"
    "         this.drawDownloadButton(graphics, card);\n"
    "      }\n",
    "draw custom download control"
)

marker = "   private static int categoryIcon(String category) {"
if text.count(marker) != 1:
    raise SystemExit("categoryIcon marker was not found exactly once")
text = text.replace(
    marker,
    "   private void drawDownloadButton(GuiGraphicsExtractor graphics, Card card) {\n"
    "      int x = card.x() + card.w() - 106;\n"
    "      int y = card.y() + CARD_HEIGHT - 26;\n"
    "      boolean hover = this.cursorX >= x && this.cursorX < x + 96\n"
    "         && this.cursorY >= y && this.cursorY < y + 20;\n"
    "      BuildMateGui.round(graphics, x, y, 96, 20, 7, hover ? 0xD24B5967 : 0xC43B4652);\n"
    "      BuildMateGui.ring(graphics, x, y, 96, 20, 7, 0x88A9BAC8, hover ? 0x408CD8E8 : 0x267CB8CA);\n"
    "      BuildMateIcons.draw(graphics, BuildMateIcons.ARROW_DOWN, x + 8, y + 3, 1);\n"
    "      graphics.text(this.font, Component.literal(\"Скачать\"), x + 30, y + 6, BuildMateGui.text());\n"
    "   }\n\n" + marker,
    1
)

if "firstVisibleRow" in text or "maxFirstRow" in text:
    raise SystemExit("Old row-step scroll state remains after patch")
source.write_text(text, encoding="utf-8")
print("Applied smooth catalogue scrolling:", source)
