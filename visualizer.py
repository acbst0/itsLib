"""
ITSVisualizer - Görselleştirme Modülü
=====================================

Heatmap ve benzerlik sonuçlarını görselleştirmek için yardımcı fonksiyonlar.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
from typing import Dict, Any, Optional, Tuple, List


class ITSVisualizer:
    """İntihal Tespit Sistemi - Görselleştirme Sınıfı
    
    Heatmap ve benzerlik sonuçlarını görselleştirmek için kullanılır.
    
    Örnek Kullanım:
        >>> from itsLib import ITSClient, ITSVisualizer
        >>> client = ITSClient("https://localhost")
        >>> visualizer = ITSVisualizer()
        >>> 
        >>> heatmap_data = client.get_heatmap(123)
        >>> visualizer.plot_heatmap(heatmap_data, save_path="heatmap.png")
    """
    
    def __init__(self, style: str = "default", dpi: int = 100):
        """ITSVisualizer başlatıcı
        
        Args:
            style: Matplotlib stili (örn: "default", "seaborn", "ggplot")
            dpi: Görsel çözünürlüğü (dots per inch)
        """
        self.style = style
        self.dpi = dpi
        
        # Özel renk paleti (yeşil -> sarı -> turuncu -> kırmızı)
        self.colors = ['#22c55e', '#84cc16', '#eab308', '#f97316', '#ef4444']
        self.cmap = LinearSegmentedColormap.from_list('similarity', self.colors)
        
        # Matplotlib stilini ayarla
        if style != "default":
            plt.style.use(style)
    
    def plot_heatmap(
        self,
        heatmap_data: Dict[str, Any],
        save_path: Optional[str] = None,
        show: bool = True,
        figsize: Tuple[int, int] = (14, 10),
        title: Optional[str] = None,
        show_sentences: bool = True,
        max_sentence_length: int = 40
    ) -> Optional[plt.Figure]:
        """Heatmap görselleştir
        
        Args:
            heatmap_data: client.get_heatmap() sonucu
            save_path: Kaydedilecek dosya yolu (None ise kaydedilmez)
            show: Görseli ekranda göster
            figsize: Görsel boyutu (width, height)
            title: Görsel başlığı (None ise otomatik)
            show_sentences: Cümleleri eksen etiketlerinde göster
            max_sentence_length: Maksimum cümle uzunluğu (karakter)
            
        Returns:
            matplotlib Figure objesi (show=False ise)
            
        Raises:
            ValueError: Geçersiz heatmap verisi
            
        Örnek:
            >>> visualizer = ITSVisualizer()
            >>> heatmap_data = client.get_heatmap(123)
            >>> visualizer.plot_heatmap(heatmap_data, save_path="heatmap.png")
        """
        # Validasyon
        required_keys = ['text-id', 'heatmap', 'own-sentences', 'most-similar-sentences']
        for key in required_keys:
            if key not in heatmap_data:
                raise ValueError(f"Heatmap verisinde '{key}' alanı eksik")
        
        # Veriyi numpy array'e çevir
        matrix = np.array(heatmap_data['heatmap'])
        
        if matrix.size == 0:
            raise ValueError("Heatmap matrisi boş")
        
        # Figure oluştur
        fig, ax = plt.subplots(figsize=figsize, dpi=self.dpi)
        
        # Heatmap çiz
        im = ax.imshow(matrix, cmap=self.cmap, aspect='auto', vmin=0, vmax=1)
        
        # Colorbar ekle
        cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        cbar.set_label('Benzerlik Oranı', rotation=270, labelpad=20, fontsize=11)
        
        # Eksen etiketlerini ayarla
        own_sentences = heatmap_data['own-sentences']
        similar_sentences = heatmap_data['most-similar-sentences']
        
        if show_sentences and len(own_sentences) <= 50 and len(similar_sentences) <= 50:
            # Cümleleri kısalt
            own_labels = [
                self._truncate_text(s, max_sentence_length) 
                for s in own_sentences
            ]
            similar_labels = [
                self._truncate_text(s, max_sentence_length) 
                for s in similar_sentences
            ]
            
            ax.set_xticks(range(len(similar_sentences)))
            ax.set_yticks(range(len(own_sentences)))
            ax.set_xticklabels(similar_labels, rotation=45, ha='right', fontsize=8)
            ax.set_yticklabels(own_labels, fontsize=8)
        else:
            # Çok fazla cümle varsa sadece indeks göster
            ax.set_xticks(range(0, len(similar_sentences), max(1, len(similar_sentences) // 20)))
            ax.set_yticks(range(0, len(own_sentences), max(1, len(own_sentences) // 20)))
            ax.set_xticklabels([f"C{i+1}" for i in ax.get_xticks()], fontsize=9)
            ax.set_yticklabels([f"C{i+1}" for i in ax.get_yticks()], fontsize=9)
        
        # Eksen etiketleri
        ax.set_xlabel('Benzer Metin Cümleleri', fontsize=12, fontweight='bold')
        ax.set_ylabel('Kontrol Edilen Metin Cümleleri', fontsize=12, fontweight='bold')
        
        # Başlık
        if title is None:
            text_id = heatmap_data['text-id']
            similar_id = heatmap_data.get('most-similar-text-id', 'N/A')
            title = f'Benzerlik Haritası\nMetin ID: {text_id} ↔ En Benzer Metin ID: {similar_id}'
        
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Grid ekle
        ax.set_xticks(np.arange(matrix.shape[1]) - 0.5, minor=True)
        ax.set_yticks(np.arange(matrix.shape[0]) - 0.5, minor=True)
        ax.grid(which="minor", color="white", linestyle='-', linewidth=0.5)
        
        # Layout optimize et
        plt.tight_layout()
        
        # Kaydet
        if save_path:
            plt.savefig(save_path, dpi=self.dpi, bbox_inches='tight')
            print(f"✅ Heatmap kaydedildi: {save_path}")
        
        # Göster
        if show:
            plt.show()
        else:
            return fig
        
        plt.close()
    
    def plot_similarity_distribution(
        self,
        heatmap_data: Dict[str, Any],
        save_path: Optional[str] = None,
        show: bool = True,
        figsize: Tuple[int, int] = (12, 6)
    ) -> Optional[plt.Figure]:
        """Benzerlik dağılımını histogram olarak göster
        
        Args:
            heatmap_data: client.get_heatmap() sonucu
            save_path: Kaydedilecek dosya yolu
            show: Görseli ekranda göster
            figsize: Görsel boyutu
            
        Returns:
            matplotlib Figure objesi (show=False ise)
            
        Örnek:
            >>> visualizer.plot_similarity_distribution(heatmap_data, save_path="dist.png")
        """
        matrix = np.array(heatmap_data['heatmap'])
        similarities = matrix.flatten()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize, dpi=self.dpi)
        
        # Histogram
        ax1.hist(similarities, bins=50, color='#3b82f6', alpha=0.7, edgecolor='black')
        ax1.axvline(similarities.mean(), color='red', linestyle='--', 
                   linewidth=2, label=f'Ortalama: {similarities.mean():.3f}')
        ax1.axvline(np.median(similarities), color='green', linestyle='--', 
                   linewidth=2, label=f'Medyan: {np.median(similarities):.3f}')
        ax1.set_xlabel('Benzerlik Oranı', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Frekans', fontsize=11, fontweight='bold')
        ax1.set_title('Benzerlik Dağılımı (Histogram)', fontsize=12, fontweight='bold')
        ax1.legend()
        ax1.grid(alpha=0.3)
        
        # Box plot
        bp = ax2.boxplot(similarities, vert=True, patch_artist=True,
                        boxprops=dict(facecolor='#3b82f6', alpha=0.7),
                        medianprops=dict(color='red', linewidth=2),
                        whiskerprops=dict(color='black', linewidth=1.5),
                        capprops=dict(color='black', linewidth=1.5))
        ax2.set_ylabel('Benzerlik Oranı', fontsize=11, fontweight='bold')
        ax2.set_title('Benzerlik Dağılımı (Box Plot)', fontsize=12, fontweight='bold')
        ax2.set_xticklabels(['Benzerlikler'])
        ax2.grid(alpha=0.3, axis='y')
        
        # İstatistikler
        stats_text = f"Min: {similarities.min():.3f}\n"
        stats_text += f"Max: {similarities.max():.3f}\n"
        stats_text += f"Std: {similarities.std():.3f}\n"
        stats_text += f"Q1: {np.percentile(similarities, 25):.3f}\n"
        stats_text += f"Q3: {np.percentile(similarities, 75):.3f}"
        
        ax2.text(1.15, 0.5, stats_text, transform=ax2.transAxes,
                fontsize=10, verticalalignment='center',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.suptitle(f'Benzerlik Analizi - Metin ID: {heatmap_data["text-id"]}',
                    fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=self.dpi, bbox_inches='tight')
            print(f"✅ Dağılım grafiği kaydedildi: {save_path}")
        
        if show:
            plt.show()
        else:
            return fig
        
        plt.close()
    
    def plot_top_matches(
        self,
        heatmap_data: Dict[str, Any],
        top_n: int = 10,
        save_path: Optional[str] = None,
        show: bool = True,
        figsize: Tuple[int, int] = (14, 8)
    ) -> Optional[plt.Figure]:
        """En yüksek benzerlik değerlerine sahip cümle çiftlerini göster
        
        Args:
            heatmap_data: client.get_heatmap() sonucu
            top_n: Gösterilecek en iyi eşleşme sayısı
            save_path: Kaydedilecek dosya yolu
            show: Görseli ekranda göster
            figsize: Görsel boyutu
            
        Returns:
            matplotlib Figure objesi (show=False ise)
            
        Örnek:
            >>> visualizer.plot_top_matches(heatmap_data, top_n=15, save_path="top.png")
        """
        matrix = np.array(heatmap_data['heatmap'])
        own_sentences = heatmap_data['own-sentences']
        similar_sentences = heatmap_data['most-similar-sentences']
        
        # En yüksek benzerlikleri bul
        flat_indices = np.argsort(matrix.flatten())[::-1][:top_n]
        top_matches = []
        
        for idx in flat_indices:
            row = idx // matrix.shape[1]
            col = idx % matrix.shape[1]
            similarity = matrix[row, col]
            
            top_matches.append({
                'own_idx': row,
                'similar_idx': col,
                'similarity': similarity,
                'own_sentence': own_sentences[row] if row < len(own_sentences) else "",
                'similar_sentence': similar_sentences[col] if col < len(similar_sentences) else ""
            })
        
        # Görselleştir
        fig, ax = plt.subplots(figsize=figsize, dpi=self.dpi)
        
        y_positions = range(len(top_matches))
        similarities = [m['similarity'] for m in top_matches]
        
        # Horizontal bar chart
        bars = ax.barh(y_positions, similarities, color=self.cmap(np.array(similarities)))
        
        # Etiketler
        labels = []
        for i, match in enumerate(top_matches):
            own_text = self._truncate_text(match['own_sentence'], 35)
            similar_text = self._truncate_text(match['similar_sentence'], 35)
            label = f"C{match['own_idx']+1} ↔ C{match['similar_idx']+1}\n{own_text}\n{similar_text}"
            labels.append(label)
        
        ax.set_yticks(y_positions)
        ax.set_yticklabels(labels, fontsize=8)
        ax.set_xlabel('Benzerlik Oranı', fontsize=11, fontweight='bold')
        ax.set_title(f'En Yüksek {top_n} Benzerlik Eşleşmesi', 
                    fontsize=13, fontweight='bold', pad=15)
        
        # Değerleri bar üzerine yaz
        for i, (bar, sim) in enumerate(zip(bars, similarities)):
            ax.text(sim + 0.01, i, f'{sim:.3f}', 
                   va='center', fontsize=9, fontweight='bold')
        
        ax.set_xlim(0, 1.1)
        ax.grid(alpha=0.3, axis='x')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=self.dpi, bbox_inches='tight')
            print(f"✅ En iyi eşleşmeler kaydedildi: {save_path}")
        
        if show:
            plt.show()
        else:
            return fig
        
        plt.close()
    
    def plot_summary_report(
        self,
        heatmap_data: Dict[str, Any],
        save_path: Optional[str] = None,
        show: bool = True,
        figsize: Tuple[int, int] = (16, 12)
    ) -> Optional[plt.Figure]:
        """Tüm analizleri içeren özet rapor oluştur
        
        Args:
            heatmap_data: client.get_heatmap() sonucu
            save_path: Kaydedilecek dosya yolu
            show: Görseli ekranda göster
            figsize: Görsel boyutu
            
        Returns:
            matplotlib Figure objesi (show=False ise)
            
        Örnek:
            >>> visualizer.plot_summary_report(heatmap_data, save_path="report.png")
        """
        matrix = np.array(heatmap_data['heatmap'])
        similarities = matrix.flatten()
        
        fig = plt.figure(figsize=figsize, dpi=self.dpi)
        gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)
        
        # 1. Heatmap (büyük alan)
        ax1 = fig.add_subplot(gs[0:2, 0])
        im = ax1.imshow(matrix, cmap=self.cmap, aspect='auto', vmin=0, vmax=1)
        ax1.set_title('Benzerlik Isı Haritası', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Benzer Metin Cümleleri', fontsize=10)
        ax1.set_ylabel('Kontrol Edilen Metin', fontsize=10)
        plt.colorbar(im, ax=ax1, fraction=0.046)
        
        # 2. Histogram
        ax2 = fig.add_subplot(gs[0, 1])
        ax2.hist(similarities, bins=40, color='#3b82f6', alpha=0.7, edgecolor='black')
        ax2.axvline(similarities.mean(), color='red', linestyle='--', linewidth=2)
        ax2.set_title('Benzerlik Dağılımı', fontsize=11, fontweight='bold')
        ax2.set_xlabel('Benzerlik', fontsize=9)
        ax2.set_ylabel('Frekans', fontsize=9)
        ax2.grid(alpha=0.3)
        
        # 3. İstatistikler
        ax3 = fig.add_subplot(gs[1, 1])
        ax3.axis('off')
        
        stats = {
            'Metin ID': heatmap_data['text-id'],
            'Benzer Metin ID': heatmap_data.get('most-similar-text-id', 'N/A'),
            'Kendi Cümle Sayısı': len(heatmap_data['own-sentences']),
            'Benzer Cümle Sayısı': len(heatmap_data['most-similar-sentences']),
            'Ortalama Benzerlik': f"{similarities.mean():.3f}",
            'Maksimum Benzerlik': f"{similarities.max():.3f}",
            'Minimum Benzerlik': f"{similarities.min():.3f}",
            'Standart Sapma': f"{similarities.std():.3f}",
            'Medyan': f"{np.median(similarities):.3f}",
            'Yüksek Benzerlik (>0.7)': f"{(similarities > 0.7).sum()} (%{(similarities > 0.7).sum() / len(similarities) * 100:.1f})"
        }
        
        stats_text = "📊 İSTATİSTİKLER\n" + "=" * 35 + "\n\n"
        for key, value in stats.items():
            stats_text += f"{key:.<25} {value}\n"
        
        ax3.text(0.1, 0.9, stats_text, transform=ax3.transAxes,
                fontsize=10, verticalalignment='top', family='monospace',
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
        
        # 4. En yüksek benzerlikler (mini bar chart)
        ax4 = fig.add_subplot(gs[2, :])
        
        flat_indices = np.argsort(matrix.flatten())[::-1][:8]
        top_sims = []
        top_labels = []
        
        for idx in flat_indices:
            row = idx // matrix.shape[1]
            col = idx % matrix.shape[1]
            top_sims.append(matrix[row, col])
            top_labels.append(f"C{row+1}↔C{col+1}")
        
        bars = ax4.bar(range(len(top_sims)), top_sims, 
                      color=self.cmap(np.array(top_sims)))
        ax4.set_xticks(range(len(top_sims)))
        ax4.set_xticklabels(top_labels, rotation=0, fontsize=9)
        ax4.set_ylabel('Benzerlik', fontsize=10)
        ax4.set_title('En Yüksek 8 Benzerlik', fontsize=11, fontweight='bold')
        ax4.set_ylim(0, 1)
        ax4.grid(alpha=0.3, axis='y')
        
        # Değerleri bar üzerine yaz
        for bar, sim in zip(bars, top_sims):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                    f'{sim:.3f}', ha='center', va='bottom', fontsize=9)
        
        # Genel başlık
        fig.suptitle(f'İntihal Tespit Analiz Raporu - Metin #{heatmap_data["text-id"]}',
                    fontsize=15, fontweight='bold', y=0.98)
        
        if save_path:
            plt.savefig(save_path, dpi=self.dpi, bbox_inches='tight')
            print(f"✅ Özet rapor kaydedildi: {save_path}")
        
        if show:
            plt.show()
        else:
            return fig
        
        plt.close()
    
    def _truncate_text(self, text: str, max_length: int) -> str:
        """Metni kısalt
        
        Args:
            text: Kısaltılacak metin
            max_length: Maksimum uzunluk
            
        Returns:
            Kısaltılmış metin
        """
        if len(text) <= max_length:
            return text
        return text[:max_length-3] + "..."
