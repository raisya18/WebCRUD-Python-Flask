from flask import Flask, render_template, url_for, redirect, request, session, flash 
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_keys="pertemuan4"

#Konfigurasi koneksi Database MySQL
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'database_baru'
mysql = MySQL(app)

#route halaman awal
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return redirect(url_for('hal_mahasiswa'))
    return render_template('login.html')

# Route Mahasiswa
@app.route('/mahasiswa')
def hal_mahasiswa():
    cursor = mysql.connection.cursor()
    cursor.execute ('''
                    SELECT * from mahasiswa
                    ''')
    mahasiswa = cursor.fetchall()
    cursor.close()

    return render_template('mahasiswa.html', data_mahasiswa=mahasiswa)

# Route logout
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

# Route Matkul
@app.route('/mata_kuliah')
def hal_matakuliah():
    cursor = mysql.connection.cursor()
    cursor.execute ('''
                    SELECT * from mata_kuliah
                    ''')
    mata_kuliah = cursor.fetchall()
    cursor.close()

    return render_template('mata_kuliah.html', data_mata_kuliah=mata_kuliah)

# Route Tambah Mahasiswa
@app.route('/mahasiswa/tambah', methods=['GET', 'POST'])
def tambah_mahasiswa() :
    if request.method == 'GET':
        return render_template('mahasiswa/add.html')
    
    else:
        nama = request.form['nama']
        npm = request.form['npm']
        jurusan = request.form['jurusan']

        cursor = mysql.connection.cursor()
        cursor.execute(
            ''' INSERT INTO mahasiswa(nama,npm,jurusan) VALUES(%s,%s,%s) ''', 
            (nama, npm, jurusan))
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('hal_mahasiswa'))

# Route Tambah Matkul
@app.route('/mata_kuliah/tambah', methods=['GET', 'POST'])
def halaman_matakuliah() :
    if request.method == 'GET':
        return render_template('mata_kuliah/add.html')
    
    else:
        kode_matkul = request.form['kode mata kuliah']
        nama_matkul = request.form['nama mata kuliah']
        fakultas = request.form['fakultas']
        sks = request.form['sks']

        cursor = mysql.connection.cursor()
        cursor.execute(
            ''' INSERT INTO mata_kuliah(kode_matkul,nama_matkul,fakultas,sks) VALUES(%s,%s,%s,%s) ''', 
            (kode_matkul,nama_matkul,fakultas,sks))
        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('hal_matakuliah'))

# Route Edit Matkul
@app.route('/mata_kuliah/edit/<int:kode_matkul>', methods=['GET', 'POST'])
def edit_matkul(kode_matkul):
    if request.method == 'GET':
        cursor = mysql.connection.cursor()
        cursor.execute('''
        SELECT *
        FROM mata_kuliah
        WHERE kode_matkul = %s
        ''', (kode_matkul, ))
        mata_kuliah = cursor.fetchone()
        cursor.close()

        return render_template('mata_kuliah/edit.html', mata_kuliah=mata_kuliah)

    else:
        nama_matkul = request.form['nama_matkul']
        fakultas = request.form['fakultas']
        sks = request.form['sks']

        cursor = mysql.connection.cursor()
        cursor.execute('''
        UPDATE mata_kuliah
        SET
            nama_matkul = %s,
            fakultas = %s,
            sks = %s
        WHERE
            kode_matkul = %s
        ''', (nama_matkul, fakultas, sks, kode_matkul))

        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('hal_matakuliah'))

# Route Delete matkul
@app.route('/mata_kuliah/delete/<int:kode_matkul>', methods=['GET'])
def delete_matakuliah(kode_matkul) :
    if request.method == 'GET' :
        cursor = mysql.connection.cursor()
        cursor.execute(''' 
        DELETE
        FROM mata_kuliah
        WHERE kode_matkul=%s
        ''', (kode_matkul, ))
        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('hal_matakuliah'))


# Route Edit Mahasiswa
@app.route('/mahasiswa/edit/<int:npm>', methods=['GET', 'POST'])
def edit_mahasiswa(npm):
    if request.method == 'GET':
        cursor = mysql.connection.cursor()
        cursor.execute('''
        SELECT *
        FROM mahasiswa
        WHERE npm = %s
        ''', (npm, ))
        mahasiswa = cursor.fetchone()
        cursor.close()

        return render_template('mahasiswa/edit.html', mahasiswa=mahasiswa)

    else:
        nama = request.form['nama']
        jurusan = request.form['jurusan']

        cursor = mysql.connection.cursor()
        cursor.execute('''
        UPDATE mahasiswa
        SET
            nama = %s,
            jurusan = %s
        WHERE
            npm = %s
        ''', (nama, jurusan, npm))

        mysql.connection.commit()
        cursor.close()
        return redirect(url_for('hal_mahasiswa'))

# Route Delete Mahasiswa
@app.route('/mahasiswa/delete/<int:npm>', methods=['GET'])
def delete_mahasiswa(npm) :
    if request.method == 'GET' :
        cursor = mysql.connection.cursor()
        cursor.execute(''' 
        DELETE
        FROM mahasiswa
        WHERE npm=%s
        ''', (npm, ))
        mysql.connection.commit()
        cursor.close()

        return redirect(url_for('hal_mahasiswa'))

if __name__ == '__main__' :
    app.run(debug=True, port='3000')