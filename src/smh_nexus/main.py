"""PySide6 desktop entry point for SMH NEXUS Stage 1.

English is the primary locale. Persian is available as an RTL secondary locale.
"""

from __future__ import annotations

import os
from pathlib import Path
import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from . import __version__
from .core.database import NexusDatabase


def app_data_dir() -> Path:
    """Return the per-user local application data directory."""
    base = Path(os.environ.get("LOCALAPPDATA", Path.home()))
    return base / "SMH-NEXUS"


TRANSLATIONS = {
    "en": {
        "pages": [
            ("Overview", "Overview"),
            ("Live Activity", "Activity"),
            ("Sources & Adapters", "Sources"),
            ("Tasks & Sessions", "Tasks"),
            ("Knowledge Graph", "Knowledge"),
            ("Datasets", "Datasets"),
            ("Training Lab", "Training Lab"),
            ("Models", "Models"),
            ("Privacy & Permissions", "Privacy"),
            ("Settings", "Settings"),
            ("About", "About"),
        ],
        "tagline": "Personal AI Experience & Knowledge Engine",
        "local_status": "●  Local mode active\nCollection: disabled",
        "welcome": "Welcome to SMH NEXUS. Turn permitted digital activity into structured experience, knowledge and auditable datasets.",
        "events": "Stored events",
        "sources": "Active sources",
        "reviews": "Pending reviews",
        "stage_notice": "Stage 1: local foundation and desktop shell. No observer or automatic collection is active in this build.",
        "privacy": "All sources are disabled by default. Enabling a source requires explicit consent, a defined scope and a stated purpose. This build does not transmit data off-device.",
        "planned": "This section is on the product roadmap and is not implemented yet. Its status is intentionally shown accurately.",
        "about_title": "Personal AI Experience, Knowledge & Model Evolution Engine",
        "language": "Language",
    },
    "fa": {
        "pages": [
            ("نمای کلی", "Overview"),
            ("فعالیت زنده", "Activity"),
            ("منابع و اتصال‌دهنده‌ها", "Sources"),
            ("وظایف و نشست‌ها", "Tasks"),
            ("نمودار دانش", "Knowledge"),
            ("دیتاست‌ها", "Datasets"),
            ("آزمایشگاه آموزش", "Training Lab"),
            ("مدل‌ها", "Models"),
            ("حریم خصوصی و مجوزها", "Privacy"),
            ("تنظیمات", "Settings"),
            ("درباره ما", "About"),
        ],
        "tagline": "موتور تجربه و دانش هوش مصنوعی شخصی",
        "local_status": "●  حالت محلی فعال است\nجمع‌آوری داده: غیرفعال",
        "welcome": "به SMH NEXUS خوش آمدید. فعالیت‌های مجاز دیجیتال را به تجربه، دانش و دیتاست‌های قابل ارزیابی تبدیل کنید.",
        "events": "رویدادهای ذخیره‌شده",
        "sources": "منابع فعال",
        "reviews": "موارد در انتظار بازبینی",
        "stage_notice": "مرحله ۱: هسته محلی و پوسته دسکتاپ. در این نسخه هیچ ناظر یا جمع‌آوری خودکاری فعال نیست.",
        "privacy": "تمام منابع به‌صورت پیش‌فرض غیرفعال هستند. فعال‌سازی هر منبع به رضایت صریح، محدوده مشخص و هدف روشن نیاز دارد. در این نسخه داده‌ای از دستگاه خارج نمی‌شود.",
        "planned": "این بخش در نقشه راه محصول قرار دارد و هنوز پیاده‌سازی نشده است. وضعیت آن به‌درستی نمایش داده می‌شود.",
        "about_title": "موتور تجربه، دانش و تکامل مدل هوش مصنوعی شخصی",
        "language": "زبان",
    },
}


class NexusWindow(QMainWindow):
    """Initial navigable desktop shell with English-first localization."""

    def __init__(self, database: NexusDatabase) -> None:
        super().__init__()
        self.database = database
        self.locale = "en"
        self.setWindowTitle(f"SMH NEXUS  ·  v{__version__}")
        self.resize(1180, 760)
        self.setMinimumSize(900, 600)
        self._build_ui()
        self.apply_locale("en")

    def _build_ui(self) -> None:
        root = QWidget()
        self.outer = QHBoxLayout(root)
        self.outer.setContentsMargins(18, 18, 18, 18)
        self.outer.setSpacing(16)

        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(250)
        side_layout = QVBoxLayout(self.sidebar)

        self.brand = QLabel("SMH NEXUS")
        self.brand.setObjectName("Brand")
        self.tagline = QLabel()
        self.tagline.setObjectName("Muted")
        side_layout.addWidget(self.brand)
        side_layout.addWidget(self.tagline)

        self.language_label = QLabel()
        self.language_combo = QComboBox()
        self.language_combo.addItem("English", "en")
        self.language_combo.addItem("فارسی", "fa")
        self.language_combo.currentIndexChanged.connect(
            lambda _index: self.apply_locale(self.language_combo.currentData())
        )
        language_row = QHBoxLayout()
        language_row.addWidget(self.language_label)
        language_row.addWidget(self.language_combo, 1)
        side_layout.addLayout(language_row)
        side_layout.addSpacing(14)

        self.navigation = QListWidget()
        self.navigation.currentRowChanged.connect(self._show_page)
        side_layout.addWidget(self.navigation, 1)

        self.status = QLabel()
        self.status.setObjectName("Status")
        side_layout.addWidget(self.status)

        self.content = QWidget()
        content_layout = QVBoxLayout(self.content)
        content_layout.setContentsMargins(4, 0, 0, 0)
        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack)

        self.outer.addWidget(self.sidebar)
        self.outer.addWidget(self.content, 1)
        self.setCentralWidget(root)

        self.setStyleSheet("""
            QMainWindow, QWidget { background: #10151f; color: #e8edf5; font-family: 'Segoe UI'; font-size: 10pt; }
            #Sidebar, QFrame#Panel { background: #171f2d; border: 1px solid #29364a; border-radius: 12px; }
            #Brand { font-size: 21pt; font-weight: 700; color: #f4f7fb; }
            #Muted { color: #9aa9bd; }
            #Status { color: #a9d8bd; background: #172b29; border-radius: 8px; padding: 10px; }
            QListWidget { background: transparent; border: 0; outline: 0; color: #bdc9d8; }
            QListWidget::item { padding: 11px 12px; border-radius: 7px; }
            QListWidget::item:selected { background: #263d5d; color: white; }
            QLabel#PageTitle { font-size: 22pt; font-weight: 650; }
            QLabel#Metric { font-size: 24pt; font-weight: 700; color: #f3f6fb; }
            QComboBox { background: #202b3b; border: 1px solid #34445a; border-radius: 6px; padding: 6px; }
        """)

    def apply_locale(self, locale: str) -> None:
        """Rebuild localized navigation and page content."""
        if locale not in TRANSLATIONS:
            locale = "en"
        self.locale = locale
        text = TRANSLATIONS[locale]
        direction = (
            Qt.LayoutDirection.RightToLeft
            if locale == "fa"
            else Qt.LayoutDirection.LeftToRight
        )
        self.setLayoutDirection(direction)
        self.language_label.setText(text["language"])
        self.tagline.setText(text["tagline"])
        self.status.setText(text["local_status"])

        current_row = max(self.navigation.currentRow(), 0)
        self.navigation.blockSignals(True)
        self.navigation.clear()
        while self.stack.count():
            page = self.stack.widget(0)
            self.stack.removeWidget(page)
            page.deleteLater()
        for title, key in text["pages"]:
            self.navigation.addItem(title)
            self.stack.addWidget(self._make_page(title, key, text))
        self.navigation.blockSignals(False)
        self.navigation.setCurrentRow(min(current_row, self.navigation.count() - 1))
        self._show_page(self.navigation.currentRow())

    def _make_page(self, title: str, key: str, text: dict[str, object]) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(14, 8, 14, 8)
        heading = QLabel(title)
        heading.setObjectName("PageTitle")
        layout.addWidget(heading)

        if key == "Overview":
            intro = QLabel(str(text["welcome"]))
            intro.setWordWrap(True)
            intro.setObjectName("Muted")
            layout.addWidget(intro)
            metrics = QHBoxLayout()
            for value, label in (
                (str(self.database.count_events()), str(text["events"])),
                ("0", str(text["sources"])),
                ("0", str(text["reviews"])),
            ):
                panel = QFrame()
                panel.setObjectName("Panel")
                panel_layout = QVBoxLayout(panel)
                number = QLabel(value)
                number.setObjectName("Metric")
                caption = QLabel(label)
                caption.setObjectName("Muted")
                panel_layout.addWidget(number)
                panel_layout.addWidget(caption)
                metrics.addWidget(panel)
            layout.addLayout(metrics)
            notice = QLabel(str(text["stage_notice"]))
            notice.setWordWrap(True)
            notice.setObjectName("Muted")
            layout.addWidget(notice)
        elif key == "About":
            about = QLabel(
                "<h2>SMH NEXUS</h2>"
                f"<p>{text['about_title']}</p>"
                "<p><b>Seyed Mehdi Hosseini</b><br/>"
                "Computer Software Engineer and AI Specialist</p>"
                '<p><a href="mailto:dev.smh.ai@gmail.com">dev.smh.ai@gmail.com</a></p>'
                '<p><a href="https://github.com/SMH-AI-Dev/">GitHub</a><br/>'
                '<a href="https://huggingface.co/SMH-DEV-AI/">Hugging Face</a><br/>'
                '<a href="https://www.linkedin.com/in/SMH-DEV-AI/">LinkedIn</a></p>'
            )
            about.setOpenExternalLinks(True)
            about.setTextInteractionFlags(Qt.TextInteractionFlag.TextBrowserInteraction)
            about.setWordWrap(True)
            layout.addWidget(about)
        elif key == "Privacy":
            note = QLabel(str(text["privacy"]))
            note.setWordWrap(True)
            layout.addWidget(note)
        else:
            note = QLabel(str(text["planned"]))
            note.setWordWrap(True)
            note.setObjectName("Muted")
            layout.addWidget(note)

        layout.addStretch(1)
        return page

    def _show_page(self, index: int) -> None:
        if 0 <= index < self.stack.count():
            self.stack.setCurrentIndex(index)


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("SMH NEXUS")
    database = NexusDatabase(app_data_dir() / "nexus.sqlite3")
    window = NexusWindow(database)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
