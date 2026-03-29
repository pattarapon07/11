{% extends "base.html" %}

{% block title %}ลงทะเบียน - ICT12367{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card shadow">
            <div class="card-header bg-primary text-white">
                <h4 class="mb-0">แบบฟอร์มบันทึกข้อมูลประชากร</h4>
            </div>
            <div class="card-body">
                <form method="POST" action="/form/">
                    {% csrf_token %}
                    <div class="mb-3">
                        <label class="form-label">ชื่อประชากร</label>
                        <input type="text" class="form-control" name="name" placeholder="กรุณากรอกชื่อ-นามสกุล">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">อายุ</label>
                        <input type="number" class="form-control" name="age" placeholder="กรอกข้อมูลอายุเป็นตัวเลข">
                    </div>
                    
                    <div class="text-center mt-4">
                        <button type="submit" class="btn btn-success me-2">ลงทะเบียน</button>
                        <button type="reset" class="btn btn-danger">ล้างข้อมูล</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}