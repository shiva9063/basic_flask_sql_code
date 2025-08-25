from flask import Flask,render_template,request
from flask_mysqldb import MySQL

app=Flask(__name__)


# mysql
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'shiva1432'   # put your MySQL root password here
app.config['MYSQL_DB'] = 'flask_db'

# Initialize MySQL
mysql = MySQL(app)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login',methods=['POST','GET'])
def submit():
    if request.method=='POST':
        name=request.form['name']
        mobile=request.form['mobile']
        password=request.form['password']
        
    
        # storing the data in db
        # 1. open cursor
        cur=mysql.connection.cursor()
        cur.execute(
            'insert into users(name,mobile,password) values (%s,%s,%s)',
                    (name,mobile,password)
                    )
        mysql.connection.commit()
        cur.close()                                                                                          
        return render_template('result.html',name=name,mobile=mobile)
    return render_template('login_page.html')
if __name__=="__main__":
    app.run(debug=True)
