from django.urls import path
from . import views

urlpatterns = [
    path('produk/', views.list_produk, name='list_produk'),
    path('tambah/', views.tambah_produk, name='tambah_produk'),
    path('edit/<int:pk>/', views.edit_produk, name='edit_produk'),
    path('hapus/<int:pk>/', views.hapus_produk, name='hapus_produk'),
    path('transaksi/', views.list_transaksi, name='list_transaksi'),


    #pelanggan
    path('pelanggan/', views.list_pelanggan, name='list_pelanggan'),
    path('pelanggan/tambah/', views.tambah_pelanggan, name='tambah_pelanggan'),
    path('pelanggan/edit/<int:pk>/', views.edit_pelanggan, name='edit_pelanggan'),
    path('pelanggan/hapus/<int:pk>/', views.hapus_pelanggan, name='hapus_pelanggan'),


    #dashboard
    path('', views.dashboard, name='dashboard'),

    #transaksi
    path('transaksi/', views.list_transaksi, name='list_transaksi'),
    path('transaksi/tambah/', views.tambah_transaksi, name='tambah_transaksi'),
    path('transaksi/edit/<int:pk>/', views.edit_transaksi, name='edit_transaksi'),
    path('transaksi/hapus/<int:pk>/', views.hapus_transaksi, name='hapus_transaksi'),
    
    #kategori
    path('kategori/', views.list_kategori, name='list_kategori'),
    # path('kategori/tambah/', views.tambah_kategori, name='tambah_kategori'),
    # path('kategori/edit/<int:pk>/', views.edit_kategori, name='edit_kategori'),
    # path('kategori/hapus/<int:pk>/', views.hapus_kategori, name='hapus_kategori'),

    path('supplier/', views.list_supplier, name='list_supplier'),
     
    path('stok/', views.list_stok, name='list_stok'),
    
    path('user/', views.list_user, name='list_user'),
    
    path('log-aktivitas/', views.list_log_aktivitas, name='list_log_aktivitas'),
    
    path('pembelian/', views.list_pembelian, name='list_pembelian'),
    

]
