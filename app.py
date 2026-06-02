from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False
db=SQLAlchemy(app)
class todo(db.Model):
    sno= db.Column(db.Integer,primary_key=True)
    title= db.Column(db.String(200),nullable=False)
    desc= db.Column(db.String(500),nullable=True)
    date_created= db.Column(db.DateTime,default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"{self.sno}-{self.title}"
@app.route("/",methods=['GET','POST'])
def hello_world():
    if request.method=='POST':
        print('POST')
        title = request.form.get("title")
        description = request.form.get("description")
        print(title, description)# save to DB here
        new_Todo=todo(title=title,desc=description)
        db.session.add(new_Todo)
        db.session.commit()
        return redirect("/")
    alltodo=todo.query.all()
    
    return render_template('index.html',alltodo=alltodo)
   #return "<p>Hello, World!</p>"
@app.route('/update/<int:id>',methods=['GET','POST'])
def update(id):
    if request.method=='POST':
        title = request.form.get("title")
        description = request.form.get("description")
        new_Todo = todo.query.filter_by(sno=id).first()
        new_Todo.title= title
        new_Todo.desc= description
        db.session.commit()
        return redirect("/")
    Todo=todo.query.filter_by(sno=id).first()
    return render_template('up.html',Todo=Todo)
@app.route("/delete/<int:sno>")
def delete(sno):
    dele=todo.query.filter_by(sno=sno).first()
    db.session.delete(dele)
    db.session.commit()
    return redirect("/")
if __name__=="__main__":
    app.run(debug=True,port=8000)
