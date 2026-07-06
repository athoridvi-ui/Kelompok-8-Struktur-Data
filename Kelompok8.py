class HashNode:
    def __init__(self, key, value):
        self.key = key      # ID Produk
        self.value = value  # Info Produk (Nama, Kategori, Harga, Rating)
        self.next = None

class HashTable:
    def __init__(self, capacity=10):
        self.capacity = capacity
        self.table = [None] * self.capacity

    def _hash_function(self, key):
        # Hash function sederhana berbasis string atau integer ID
        return hash(key) % self.capacity

    def insert(self, key, value):
        index = self._hash_function(key)
        if self.table[index] is None:
            self.table[index] = HashNode(key, value)
        else:
            current = self.table[index]
            while current:
                if current.key == key:
                    current.value = value  # Update jika sudah ada
                    return
                if current.next is None:
                    break
                current = current.next
            current.next = HashNode(key, value)

    def search(self, key):
        index = self._hash_function(key)
        current = self.table[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None  # O(1) rata-rata jika kapasitas memadai

class PriorityQueue:
    def __init__(self):
        self.heap = []

    def insert(self, item, priority):
        self.heap.append((priority, item))
        self.bubble_up(len(self.heap) - 1)

    def ekstrak_max(self):
        if not self.heap:
            return None
        max_item = self.heap[0][1]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.bubble_down(0)
        return max_item

    def bubble_up(self, index):
        parent_index = (index - 1) // 2
        if parent_index >= 0 and self.heap[parent_index] < self.heap[index]:
            self.heap[parent_index], self.heap[index] = self.heap[index], self.heap[parent_index]
            self.bubble_up(parent_index)

    def bubble_down(self, index):
        left_child_index = 2 * index + 1
        right_child_index = 2 * index + 2
        largest = index
        if left_child_index < len(self.heap) and self.heap[left_child_index] > self.heap[largest]:
            largest = left_child_index
        if right_child_index < len(self.heap) and self.heap[right_child_index] > self.heap[largest]:
            largest = right_child_index
        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self.bubble_down(largest)

    def is_empty(self):
        return len(self.heap) == 0

class WeightGraph:
    def __init__(self):
        self.adj_list = {}

    def add_vertex(self, vertex):
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []

    def add_edge(self, vertex1, vertex2, weight):
        if vertex1 not in self.adj_list:
            self.add_vertex(vertex1)
        if vertex2 not in self.adj_list:
            self.add_vertex(vertex2)
        self.adj_list[vertex1].append((vertex2, weight))
        self.adj_list[vertex2].append((vertex1, weight))  # Jika graf tidak berarah

class Ecommerce:
    def __init__(self):
        self.products = HashTable()
        self.orders = []
        self.customers = {}
        self.relationship_graph = WeightGraph()

    def tambah_produk(self, id_produk, nama, harga, kategori, rating=0):
        info_produk = {
            "nama": nama,
            "harga": harga,
            "kategori": kategori,
            "rating": rating
        }
        self.products.insert(id_produk, info_produk)
        self.relationship_graph.add_vertex(id_produk)

    def hubungan_produk(self, id_produk1, id_produk2, weight):
        if self.products.search(id_produk1) is None or self.products.search(id_produk2) is None:
            raise ValueError("Salah satu produk tidak ada dalam katalog")
        self.relationship_graph.add_edge(id_produk1, id_produk2, weight)

    def dapatkan_rekomendasi(self, id_produk):
        produk = self.products.search(id_produk)
        if produk is None:
            print("Produk tidak ditemukan.")
            return

        print(f"\n---- produk yang anda lihat: {produk['nama']} ----")

        if id_produk not in self.relationship_graph.adj_list or not self.relationship_graph.adj_list[id_produk]:
            print("Tidak ada rekomendasi untuk produk ini.")
            return

        priority_queue = PriorityQueue()
        tetangga = self.relationship_graph.adj_list[id_produk]
        for produk_terkait, bobot in tetangga:
            priority_queue.insert(produk_terkait, bobot)

        print("Rekomendasi produk terkait:")
        no = 1
        while not priority_queue.is_empty():
            id_rek = priority_queue.ekstrak_max()
            info_produk = self.products.search(id_rek)
            if info_produk is None:
                continue
            print(f"{no}. {info_produk['nama']} - Harga: {info_produk['harga']} - Kategori: {info_produk['kategori']} - Rating: {info_produk['rating']}")
            no += 1


if __name__ == "__main__":
    sys_rec = Ecommerce()
    sys_rec.tambah_produk("P001", "Laptop Gaming", 15000000, "Elektronik", 4.7)
    sys_rec.tambah_produk("P002", "Mouse Gaming", 500000, "Aksesoris", 4.3)
    sys_rec.tambah_produk("P003", "Keyboard Mechanical", 1000000, "Aksesoris", 4.5)
    sys_rec.hubungan_produk("P001", "P002", 5)
    sys_rec.hubungan_produk("P001", "P003", 3)

    while True:
        print("\n===== Menu Ecommerce =====")
        print("1. Lihat Katalog Produk")
        print("2. Pilih produk dan dapatkan rekomendasi")
        print("3. Keluar")
        pilihan = input("Masukkan pilihan Anda: ")

        if pilihan == "1":
            print("\nKatalog Produk:")
            for id_produk in sys_rec.relationship_graph.adj_list.keys():
                info_produk = sys_rec.products.search(id_produk)
                if info_produk:
                    print(f"ID: {id_produk} - Nama: {info_produk['nama']} - Harga: {info_produk['harga']} - Kategori: {info_produk['kategori']} - Rating: {info_produk['rating']}")
        elif pilihan == "2":
            id_produk = input("Masukkan ID produk yang ingin Anda lihat: ")
            if sys_rec.products.search(id_produk):
                sys_rec.dapatkan_rekomendasi(id_produk)
            else:
                print("Produk tidak ditemukan.")
        elif pilihan == "3":
            print("Terima kasih telah menggunakan sistem rekomendasi kami!")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")
            