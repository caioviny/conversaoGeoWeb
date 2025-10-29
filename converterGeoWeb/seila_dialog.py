# -*- coding: utf-8 -*-
"""
Interface Premium para o plugin Converter
Estrutura moderna com janela flutuante - Versão Compacta com Localidade
Tema: Geotec
"""
from qgis.PyQt import uic
from qgis.PyQt.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QComboBox,
    QPushButton, QLineEdit, QFrame, QGraphicsDropShadowEffect, QToolButton, QProgressBar
)
from qgis.PyQt.QtCore import Qt, QPropertyAnimation, QEasingCurve, pyqtProperty, QPoint, QRect
from qgis.PyQt.QtGui import QColor, QFont, QPainter, QPainterPath, QPixmap
import os

class ModernComboBox(QComboBox):
    """ComboBox customizado com animação"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self._border_color = QColor("#e0e0e0")

    def get_border_color(self):
        return self._border_color

    def set_border_color(self, color):
        self._border_color = color
        self.update()

    border_color = pyqtProperty(QColor, get_border_color, set_border_color)

    def enterEvent(self, event):
        self.animate_border(QColor("#4fa3d1"))
        super().enterEvent(event)

    def leaveEvent(self, event):
        if not self.hasFocus():
            self.animate_border(QColor("#e0e0e0"))
        super().leaveEvent(event)

    def animate_border(self, color):
        anim = QPropertyAnimation(self, b"border_color")
        anim.setDuration(200)
        anim.setStartValue(self._border_color)
        anim.setEndValue(color)
        anim.setEasingCurve(QEasingCurve.InOutQuad)
        anim.start()

class ModernButton(QPushButton):
    """Botão customizado com efeitos"""
    def __init__(self, text, primary=False, parent=None):
        super().__init__(text, parent)
        self.primary = primary
        self.setMouseTracking(True)
        self._hover = False

    def enterEvent(self, event):
        self._hover = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hover = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        rect = self.rect()
        path = QPainterPath()
        path.addRoundedRect(rect.x(), rect.y(), rect.width(), rect.height(), 6, 6)
        if self.primary:
            if self.isDown():
                painter.fillPath(path, QColor("#0055a6"))
            elif self._hover:
                painter.fillPath(path, QColor("#0066cc"))
            else:
                painter.fillPath(path, QColor("#0073e6"))
            painter.setPen(QColor("white"))
        else:
            if self.isDown():
                painter.fillPath(path, QColor("#5a6268"))
            elif self._hover:
                painter.fillPath(path, QColor("#6c757d"))
            else:
                painter.fillPath(path, QColor("#7a8288"))
            painter.setPen(QColor("white"))
        font = QFont("Segoe UI", 9, QFont.DemiBold)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, self.text())

class CloseButton(QPushButton):
    """Botão de fechar customizado (área clicável ampliada)"""
    def __init__(self, parent=None):
        super().__init__("✕", parent)
        self.setFixedSize(27, 50)
        self.setCursor(Qt.PointingHandCursor)
        self._hover = False
        self.setMouseTracking(True)

    def enterEvent(self, event):
        self._hover = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hover = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        rect = self.rect()
        radius = 13
        circle_rect = rect.adjusted(
            (rect.width() - 2*radius) // 2,
            (rect.height() - 2*radius) // 2,
            -(rect.width() - 2*radius) // 2,
            -(rect.height() - 2*radius) // 2
        )
        if self.isDown():
            painter.setBrush(QColor("#004080"))
        elif self._hover:
            painter.setBrush(QColor("#0073e6"))
        else:
            painter.setBrush(QColor("#f5f5f5"))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(circle_rect)
        painter.setPen(QColor("white") if self._hover or self.isDown() else QColor("#666666"))
        font = QFont("Arial", 10, QFont.Bold)
        painter.setFont(font)
        painter.drawText(rect, Qt.AlignCenter, "✕")

    def hitButton(self, point: QPoint) -> bool:
        rect = self.rect()
        hit_rect = QRect(
            rect.x() - 7,
            rect.y(),
            rect.width() + 14,
            rect.height()
        )
        return hit_rect.contains(point)

class ConverterDialog(QDialog):
    """Interface Premium do Converter - Versão Compacta com Localidade"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Converter")
        self.setFixedSize(360, 465)  # Ajustado para remover os botões
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setup_ui()
        self.apply_styles()
        self.load_logo()

    def setup_ui(self):
        """Configura a interface do usuário"""
        # Container principal com sombra
        main_container = QFrame(self)
        main_container.setObjectName("mainContainer")
        main_container.setGeometry(8, 8, 344, 449)
        # Sombra
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(3)
        shadow.setColor(QColor(0, 0, 0, 35))
        main_container.setGraphicsEffect(shadow)
        layout = QVBoxLayout(main_container)
        layout.setSpacing(8)
        layout.setContentsMargins(16, 16, 16, 16)
        # Botão de fechar
        self.btnClose = CloseButton(main_container)
        self.btnClose.setObjectName("btnClose")
        self.btnClose.move(main_container.width() - 36, 8)
        self.btnClose.clicked.connect(self.close)
        self.btnClose.raise_()
        # Logo
        self.logo_label = QLabel(main_container)
        self.logo_label.setAlignment(Qt.AlignCenter)
        self.logo_label.setMaximumHeight(35)
        self.logo_label.setStyleSheet("background: transparent;")
        layout.addWidget(self.logo_label)
        # Header com ícone
        header_layout = QHBoxLayout()
        icon_label = QLabel("🗺")
        icon_label.setStyleSheet("font-size: 18px;")
        title_container = QVBoxLayout()
        title_container.setSpacing(1)
        title = QLabel("Converter")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 10, QFont.Bold))
        subtitle = QLabel("Converte os dados de uma quadra para geo web")
        subtitle.setObjectName("subtitle")
        subtitle.setFont(QFont("Segoe UI", 7))
        title_container.addWidget(title)
        title_container.addWidget(subtitle)
        header_layout.addWidget(icon_label)
        header_layout.addLayout(title_container)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        # Separador
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setObjectName("separator")
        layout.addWidget(separator)
        # Layout horizontal para pasta e botão
        pasta_layout = QHBoxLayout()
        pasta_layout.setSpacing(8)
        # Botão selecionar pasta
        self.Toolbtn = QToolButton()
        self.Toolbtn.setText("...")
        self.Toolbtn.setFixedSize(40, 36)
        # Input pasta
        self.lblPasta = QLineEdit()
        self.lblPasta.setObjectName("lblPasta")
        self.lblPasta.setPlaceholderText("Selecione a pasta")
        self.lblPasta.setFont(QFont("Segoe UI", 8))
        self.lblPasta.setMinimumHeight(34)
        self.lblPasta.setReadOnly(True)
        pasta_layout.addWidget(self.lblPasta)
        pasta_layout.addWidget(self.Toolbtn)
        layout.addLayout(pasta_layout)
        # ComboBox de Localidades
        localidade_label = QLabel("📍 Selecionar por DMA:")
        localidade_label.setFont(QFont("Segoe UI", 8, QFont.DemiBold))
        localidade_label.setStyleSheet("color: #003d7a; margin-top: 4px;")
        layout.addWidget(localidade_label)
        self.cmbLocalidade = ModernComboBox()
        self.cmbLocalidade.setObjectName("cmbLocalidade")
        self.cmbLocalidade.setFont(QFont("Segoe UI", 8))
        self.cmbLocalidade.setMinimumHeight(34)
        layout.addWidget(self.cmbLocalidade)
        # Separador OU
        ou_layout = QHBoxLayout()
        ou_layout.setSpacing(8)
        line_left = QFrame()
        line_left.setFrameShape(QFrame.HLine)
        line_left.setStyleSheet("background-color: #e0e0e0; max-height: 1px;")
        ou_label = QLabel("OU")
        ou_label.setFont(QFont("Segoe UI", 7, QFont.Bold))
        ou_label.setStyleSheet("color: #78909c;")
        ou_label.setAlignment(Qt.AlignCenter)
        line_right = QFrame()
        line_right.setFrameShape(QFrame.HLine)
        line_right.setStyleSheet("background-color: #e0e0e0; max-height: 1px;")
        ou_layout.addWidget(line_left)
        ou_layout.addWidget(ou_label)
        ou_layout.addWidget(line_right)
        layout.addLayout(ou_layout)
        # Label de informações
        self.lblInfo = QLineEdit()
        self.lblInfo.setObjectName("lblInfo")
        self.lblInfo.setReadOnly(True)
        self.lblInfo.setFont(QFont("Segoe UI", 8))
        self.lblInfo.setMinimumHeight(34)
        self.lblInfo.setAlignment(Qt.AlignCenter)
        self.lblInfo.setPlaceholderText("Nenhuma quadra selecionada")
        layout.addWidget(self.lblInfo)
        # Layout horizontal para botão Selecionar Quadra
        quadra_layout = QHBoxLayout()
        quadra_layout.setSpacing(8)
        # Botão selecionar quadra
        self.btnSelecionar = ModernButton("Desenhar Polígono", primary=True)
        self.btnSelecionar.setObjectName("btnSelecionar")
        self.btnSelecionar.setCursor(Qt.PointingHandCursor)
        self.btnSelecionar.setFont(QFont("Segoe UI", 8, QFont.DemiBold))
        self.btnSelecionar.setFixedHeight(34)
        quadra_layout.addWidget(self.btnSelecionar)
        layout.addLayout(quadra_layout)
        # ProgressBar
        self.progressBar = QProgressBar()
        self.progressBar.setObjectName("progressBar")
        self.progressBar.setValue(0)
        self.progressBar.setFixedHeight(20)
        layout.addWidget(self.progressBar)
        layout.addSpacing(5)
        layout.addStretch()
        # Botão Exportar
        self.btnProcessar = ModernButton("Exportar", primary=True)
        self.btnProcessar.setObjectName("btnProcessar")
        self.btnProcessar.setCursor(Qt.PointingHandCursor)
        self.btnProcessar.setFont(QFont("Segoe UI", 8, QFont.DemiBold))
        self.btnProcessar.setFixedHeight(34)
        layout.addWidget(self.btnProcessar)
        # Créditos dos autores
        authors_label = QLabel("Desenvolvido por Lucas, Tavares e Caio")
        authors_label.setAlignment(Qt.AlignCenter)
        authors_label.setFont(QFont("Segoe UI", 7))
        authors_label.setStyleSheet("color: #000000; margin-top: 6px;")
        layout.addWidget(authors_label)

    def apply_styles(self):
        """Aplica estilos CSS"""
        self.setStyleSheet("""
            QFrame#mainContainer {
                background-color: white;
                border-radius: 12px;
            }
            QLabel#title {
                color: #003d7a;
            }
            QLabel#subtitle {
                color: #78909c;
            }
            QFrame#separator {
                background-color: #0073e6;
                max-height: 1px;
                border: none;
            }
            QLineEdit#lblPasta {
                background-color: #f5f7fa;
                border: 2px solid #e0e0e0;
                border-radius: 7px;
                padding: 8px 12px;
                color: #37474f;
            }
            QLineEdit#lblInfo {
                background-color: #f8f9fa;
                border: 2px solid #dee2e6;
                border-radius: 7px;
                padding: 8px 12px;
                color: #000000;
            }
            QComboBox#cmbLocalidade {
                background-color: #f5f7fa;
                border: 2px solid #e0e0e0;
                border-radius: 7px;
                padding: 8px 12px;
                color: #37474f;
            }
            QComboBox#cmbLocalidade:hover {
                border: 2px solid #4fa3d1;
            }
            QComboBox#cmbLocalidade:focus {
                border: 2px solid #0073e6;
            }
            QComboBox#cmbLocalidade::drop-down {
                border: none;
                width: 25px;
            }
            QComboBox#cmbLocalidade::down-arrow {
                image: none;
                border-left: 4px solid transparent;
                border-right: 4px solid transparent;
                border-top: 6px solid #37474f;
                margin-right: 8px;
            }
            QComboBox#cmbLocalidade QAbstractItemView {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 7px;
                selection-background-color: #0073e6;
                selection-color: white;
                padding: 4px;
            }
            QToolButton {
                background-color: #0073e6;
                color: white;
                border-radius: 6px;
                padding: 0.5em 1em;
                font-weight: bold;
                border: none;
                font-size: 1em;
            }
            QToolButton:hover {
                background-color: #0066cc;
            }
            QToolButton:pressed {
                background-color: #0055a6;
            }
            QProgressBar {
                border: 2px solid #e0e0e0;
                border-radius: 7px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #0073e6;
                width: 10px;
                margin: 1px;
            }
        """)

    def load_logo(self):
        """Carrega logo"""
        try:
            current_dir = os.path.dirname(os.path.abspath(__file__))
            image_path = os.path.join(current_dir, "geotecnologia_azul.png")
            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(80, 35, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.logo_label.setPixmap(scaled_pixmap)
        except Exception as e:
            print(f"Erro ao carregar logo: {e}")

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()
