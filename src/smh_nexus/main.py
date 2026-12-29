"""PySide6 desktop entry point for SMH NEXUS Stage 1."""

from __future__ import annotations

import os
from pathlib import Path
import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from . import __version__
from .core.database import NexusDatabase


def app_data_dir() -> Path:
    base = Path(os.environ.get("LOCALAPPDATA", Path.home()))
    return base / "SMH-NEXUS"


class NexusWindow(QMainWindow):
    """Initial navigable desktop shell with honest Stage 1 status."""

    PAGES = [
        ("نمای کلی", "Overview"),
        ("فعالیت‌ها", "Activity"),
        ("منابع و ایجنت‌ها", "Sources"),
        ("وظایف و نشست‌ها", "Tasks"),
        ("دانش", "Knowledge"),
        ("دیتاست‌ها", "Datasets"),
        ("آزمایشگاه آموزش", "Training Lab"),
        ("مدل‌ها", "Models"),
        ("حریم خصوصی و مجوزها", "Privacy"),
        ("تنظیمات", "Settings"),
        ("درباره ما", "About"),
    ]

    def __init__(self, database: NexusDatabase) -> None:
        super().__init__()
        self.database = database
        self.setWindowTitle(f"SMH NEXUS  ·  v{__version__}")
        self.resize(1180, 760)
        self.setMinimumSize(900, 600)
        self.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self._build_ui()
        self._show_page(0)

    def _build_ui(self) -> None:
        root = QWidget()
        outer = QHBoxLayout(root)
        outer.setContentsMargins(18, 18, 18, 18)
        outer.setSpacing(16)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(235)
        side_layout = QVBoxLayout(sidebar)
        brand = QLabel("SMH NEXUS")
        brand.setObjectName("Brand")
        subtitle = QLabel("موتور تجربه و تکامل هوش مصنوعی")
        subtitle.setObjectName("Muted")
        side_layout.addWidget(brand)
        side_layout.addWidget(subtitle)
        side_layout.addSpacing(20)

        self.navigation = QListWidget()
        for title, _ in self.PAGES:
            self.navigation.addItem(title)
        self.navigation.currentRowChanged.connect(self._show_page)
        side_layout.addWidget(self.navigation, 1)

        status = QLabel("●  حالت محلی فعال است\nجمع‌آوری داده: غیرفعال")
        status.setObjectName("Status")
        side_layout.addWidget(status)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(4, 0, 0, 0)
        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack)

        for title, key in self.PAGES:
            self.stack.addWidget(self._make_page(title, key))

        outer.addWidget(sidebar)
        outer.addWidget(content, 1)
        self.setCentralWidget(root)
        self.navigation.setCurrentRow(0)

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
            QPushButton { background: #315b8e; color: white; border: 0; border-radius: 7px; padding: 9px 14px; }
            QPushButton:hover { background: #3d70ad; }
        """)

    def _make_page(self, title: str, key: str) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(14, 8, 14, 8)
        heading = QLabel(title)
        heading.setObjectName("PageTitle")
        layout.addWidget(heading)

        if key == "Overview":
            intro = QLabel(
                "به SMH NEXUS خوش آمدید. این زیرساخت برای تبدیل فعالیت‌های مجاز "
                "به تجربه، دانش و دیتاست‌های قابل ارزیابی طراحی شده است."
            )
            intro.setWordWrap(True)
            intro.setObjectName("Muted")
            layout.addWidget(intro)
            metrics = QHBoxLayout()
            for value, label in (
                (str(self.database.count_events()), "رویداد ذخیره‌شده"),
                ("0", "منبع فعال"),
                ("0", "مورد در انتظار بازبینی"),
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
            notice = QLabel(
                "مرحله ۱: هسته محلی و پوسته برنامه. هیچ ناظر یا جمع‌آوری خودکاری "
                "در این نسخه فعال نیست."
            )
            notice.setWordWrap(True)
            notice.setObjectName("Muted")
            layout.addWidget(notice)
        elif key == "About":
            about = QLabel(
                "<h2>SMH NEXUS</h2>"
                "<p>Personal AI Experience, Knowledge &amp; Model Evolution Engine</p>"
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
            note = QLabel(
                "تمام منابع در ابتدا غیرفعال هستند. فعال‌سازی هر منبع، محدوده دسترسی "
                "و هدف استفاده باید با رضایت صریح انجام شود. انتقال داده به بیرون "
                "از دستگاه در این مرحله وجود ندارد."
            )
            note.setWordWrap(True)
            layout.addWidget(note)
        else:
            note = QLabel(
                "این بخش در نقشه راه پروژه قرار دارد و هنوز پیاده‌سازی نشده است. "
                "وضعیت آن در رابط کاربری عمداً به‌عنوان قابلیت آینده نمایش داده می‌شود."
            )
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
