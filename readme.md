# MBTI Personality Prediction using Word2Vec and LSTM

Proyek ini merupakan implementasi Natural Language Processing (NLP) untuk memprediksi tipe kepribadian MBTI berdasarkan teks yang ditulis oleh pengguna.

## Dataset
Dataset berisi kumpulan teks pengguna yang telah diberi label tipe MBTI. Data digunakan untuk melatih model klasifikasi berbasis deep learning.

## Metode
- Word2Vec digunakan untuk merepresentasikan kata ke dalam bentuk vektor numerik
- LSTM digunakan untuk menangkap hubungan sekuensial dan konteks dalam teks
- Model dikembangkan menggunakan TensorFlow dan Keras

## Arsitektur Model
- Embedding Layer (menggunakan bobot Word2Vec)
- LSTM Layer
- Dropout Layer
- Dense Output Layer (16 kelas MBTI)
- Softmax Activation

## Backend
Backend dibangun menggunakan FastAPI untuk melayani prediksi MBTI melalui REST API.

## Frontend
Frontend dibuat menggunakan HTML, CSS, dan JavaScript untuk memungkinkan pengguna memasukkan teks dan melihat hasil prediksi MBTI.

## Cara Menjalankan Backend
```bash
uvicorn app:app --reload
