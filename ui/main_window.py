from PySide6.QtWidgets import (QMainWindow, QTabWidget, QWidget, QVBoxLayout, 
                             QPushButton, QLabel, QProgressBar, QListWidget)
from PySide6.QtCore import Qt, QThread
from ui.style import DIT_STYLE
from core.snapshot_engine import SnapshotEngine
from core.recovery_engine import RecoveryWorker

class SnapRestoreApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SnapRestore v1.0")
        self.resize(800, 500)
        self.expert_mode = False
        
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)
        
        self.init_snapshot_tab()
        self.init_recover_tab()
        
    def init_snapshot_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.addWidget(QLabel("Source Volume: /System/Volumes/Data"))
        btn = QPushButton("Create CARD Snapshot")
        btn.clicked.connect(self.take_snap)
        layout.addWidget(btn)
        self.tabs.addTab(tab, "1. Snapshot")

    def take_snap(self):
        success, msg = SnapshotEngine.create_snapshot("/")
        print(msg)

    def init_recover_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)
        self.progress = QProgressBar()
        self.log_label = QLabel("Ready")
        layout.addWidget(QLabel("Available Snapshots:"))
        layout.addWidget(QListWidget())
        layout.addWidget(self.log_label)
        layout.addWidget(self.progress)
        self.tabs.addTab(tab, "2. Recover")
