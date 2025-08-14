from django import forms
from .models import Produk
from .models import Pelanggan
from .models import Transaksi

class PelangganForm(forms.ModelForm):
    class Meta:
        model = Pelanggan
        fields = ['nama', 'email', 'no_hp', 'alamat', 'jenis_kelamin']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '08xxxxxxxxxx'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'jenis_kelamin': forms.Select(attrs={'class': 'form-control'}),
        }

class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ['nama', 'harga', 'stok', 'kategori', 'deskripsi']
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control'}),
            'harga': forms.NumberInput(attrs={'class': 'form-control'}),
            'stok': forms.NumberInput(attrs={'class': 'form-control'}),
            'kategori': forms.Select(attrs={'class': 'form-select'}),
            'deskripsi': forms.Textarea(attrs={'class': 'form-control'}),
        }
        
class TransaksiForm(forms.ModelForm):
    class Meta:
        model = Transaksi
        fields = ['pelanggan', 'produk', 'jumlah', 'catatan']
        widgets = {
            'pelanggan': forms.Select(attrs={'class': 'form-select'}),
            'produk': forms.Select(attrs={'class': 'form-select'}),
            'jumlah': forms.NumberInput(attrs={'class': 'form-control'}),
            'catatan': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),
        }
