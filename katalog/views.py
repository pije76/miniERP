from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.utils import timezone
import datetime
from django.http import JsonResponse
from .models import (
    Produk,
    Pelanggan,
    Penjualan,
    Supplier,
    Transaksi,
    Kategori,
    StokMasuk,
    StokKeluar,
    ReturPenjualan,
    User,
    Gudang,
    Diskon,
    LogAktivitas,
    Pembelian,
    DetailPembelian,
    Satuan,
)
from django.db.models.functions import TruncDay
from .forms import (
    ProdukForm,
    PelangganForm,
    TransaksiForm,
)
import json

#transaksi
def list_transaksi(request):
    transaksi_list = Transaksi.objects.all()
    form = TransaksiForm()
    return render(request, 'katalog/list_transaksi.html', {
        'transaksi': transaksi_list,
        'form' : form
    })

def tambah_transaksi(request):
    if request.method == 'POST':
        form = TransaksiForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_transaksi')
    else:
        form = TransaksiForm()
        
    return render(request, 'katalog/form_transaksi.html', {
        'transaksi_list' : Transaksi.objects.all(),
        'form': form, 
        'judul': 'Tambah Transaksi'
    })

def edit_transaksi(request, pk):
    transaksi = get_object_or_404(Transaksi, pk=pk)

    if request.method == 'POST':
        form = TransaksiForm(request.POST, instance=transaksi)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': True})
            return redirect('list_transaksi')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = {
            'pelanggan': {'nama': transaksi.pelanggan.nama},  # Adjust based on your model
            'produk': {'nama': transaksi.produk.nama},  # Adjust based on your model
            'jumlah': transaksi.jumlah,
            'tanggal': transaksi.tanggal,
            'catatan': transaksi.catatan,
        }
        return JsonResponse(data)

    form = TransaksiForm(instance=transaksi)
    return render(request, 'list_pelanggan.html', {'form': form})

def hapus_transaksi(request, pk):
    transaksi = get_object_or_404(Transaksi, pk=pk)
    if request.method == 'POST':
        transaksi.delete()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'success': True})
        return redirect('list_transaksi')
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

#pelangan
def list_pelanggan(request):
    data = Pelanggan.objects.all()
    form = PelangganForm()
    return render(request, 'katalog/list_pelanggan.html', {
        'pelanggan': data,
        'form': form
    }) 
    
def daftar_pelanggan(request):
    pelanggan = Pelanggan.objects.all()
    # Ambil data pelanggan bulanan
    today = timezone.now().date()
    start_date = today - datetime.timedelta(days=30)
    monthly_counts = Pelanggan.objects.filter(
        tanggal_bergabung__range=[start_date, today]
    ).annotate(
        day=TruncDay('tanggal_bergabung')
    ).values('day').annotate(count=Count('id')).order_by('day')
    # Format data untuk chart
    labels = [item['day'].strftime('%d %b') for item in monthly_counts]
    data = [item['count'] for item in monthly_counts]
    context = {
        'pelanggan': pelanggan,
        'monthly_labels': labels,
        'monthly_data': data,
    }
    print(context)  # Tambahkan ini untuk debugging
    return render(request, 'list_pelanggan.html', context)

def tambah_pelanggan(request):
    if request.method == 'POST':
        form = PelangganForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_pelanggan')
    else:
        form = PelangganForm()
        
    return render(request, 'katalog/list_pelanggan.html', {
        'data' : Pelanggan.objects.all(),
        'form': form, 
        'judul': 'Tambah Pelanggan'
    })

def edit_pelanggan(request, pk):
    pelanggan = get_object_or_404(Pelanggan, pk=pk)

    if request.method == 'POST':
        form = PelangganForm(request.POST, instance=pelanggan)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': True})
            return redirect('list_pelanggan')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = {
            'nama': pelanggan.nama,
            'email': pelanggan.email,
            'no_hp': pelanggan.no_hp,
            'alamat': pelanggan.alamat,
            'jenis_kelamin': pelanggan.jenis_kelamin,
        }
        return JsonResponse(data)

    form = PelangganForm(instance=pelanggan)
    return render(request, 'katalog/list_pelanggan.html', {'form': form, 'judul': 'Edit Pelanggan'})

def hapus_pelanggan(request, pk):
    pelanggan = get_object_or_404(Pelanggan, pk=pk)
    if request.method == 'POST':
        pelanggan.delete()
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'success': True})
        return redirect('list_pelanggan')
    return JsonResponse({'success': False, 'error': 'Invalid request'}, status=400)

#produk
def list_produk(request):
    produk_list = Produk.objects.all()
    
    # Buat instance dari ProdukForm
    form = ProdukForm()
    
    return render(request, 'katalog/list_produk.html', {
        'produk_list': produk_list,
        'form': form,  # Kirimkan form ke template
    })
    
def tambah_produk(request):
    if request.method == 'POST':
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_produk')
    else:
        form = ProdukForm()
    
    return render(request, 'katalog/list_produk.html', {
        'produk_list': Produk.objects.all(),
        'form': form,
    })
    
def edit_produk(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if request.method == 'POST':
        form = ProdukForm(request.POST, instance=produk)
        if form.is_valid():
            form.save()
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': True})
            return redirect('list_produk')
        else:
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        data = {
            'nama': produk.nama,
            'harga': produk.harga,
            'stok': produk.stok,
            'kategori': produk.kategori.id,
            'deskripsi': produk.deskripsi,
        }
        return JsonResponse(data)
    form = ProdukForm(instance=produk)
    return render(request, 'katalog/list_produk.html', {'form': form, 'judul': 'Edit Produk'})

def hapus_produk(request, pk):
    produk = get_object_or_404(Produk, pk=pk)
    if request.method == 'POST':
        produk.delete()
        return redirect('list_produk')
    return render(request, 'katalog/list_produk.html', {'produk': produk})

def dashboard(request):
    return render(request, 'katalog/dashboard.html')

#kategori
def list_kategori(request):
    kategori_list = Kategori.objects.all()
    diskon_list = Diskon.objects.all()
    satuan_list = Satuan.objects.all()
    return render(request, 'katalog/list_kategori.html', {
        'kategori' : kategori_list,
        'diskon': diskon_list,
        'satuan': satuan_list,
    })

#supplier
def list_supplier(request):
    supplier_list = Supplier.objects.all()
    gudang_list = Gudang.objects.all()
    retur_penjualan_list = ReturPenjualan.objects.all()
    return render(request, 'katalog/list_supplier.html', {
        'supplier': supplier_list,
        'gudang': gudang_list,
        'retur_penjualan': retur_penjualan_list
    })

#stok
def list_stok(request):
    stok_keluar_list = StokKeluar.objects.all()
    stok_masuk_list = StokMasuk.objects.all()
    return render(request, 'katalog/list_stok.html', {
        'stok_keluar': stok_keluar_list,
        'stok_masuk': stok_masuk_list
    })

#user
def list_user(request):
    user_list = User.objects.all()
    return render(request, 'katalog/list_user.html', {'user': user_list})

#log_aktivitas
def list_log_aktivitas(request):
    log_aktivitas_list = LogAktivitas.objects.all()
    return render(request, 'katalog/list_log_aktivitas.html', {'log_aktivitas': log_aktivitas_list})

#pembelian
def list_pembelian(request):
    pembelian_list = Pembelian.objects.all()
    detail_pembelian_list = DetailPembelian.objects.all()
    return render(request, 'katalog/list_pembelian.html', {
        'pembelian': pembelian_list,
        'detail_pembelian': detail_pembelian_list
    })

