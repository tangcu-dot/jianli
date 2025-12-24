import streamlit as st



# 设置页面配置

st.set_page_config(

    page_title="个人简历生成器",

    page_icon="",

    layout="wide"

)




# 主容器

st.markdown("<div class='main'>", unsafe_allow_html=True)

st.title("个人简历生成器")



# 创建两列布局

col1, col2 = st.columns(2)



with col1:

    st.markdown("<div class='section'><div class='section-title'>个人信息表单</div></div>", unsafe_allow_html=True)

    

    # 基本信息输入

    name = st.text_input("姓名")

    position = st.text_input("职位")

    phone = st.text_input("电话")

    email = st.text_input("邮箱")

    birth_date = st.date_input("出生日期")

    

    # 性别选择

    gender = st.radio("性别", ["男", "女", "其他"])

    

    # 学历选择

    education = st.selectbox("学历", ["本科", "硕士", "博士", "其他"])

    

    # 语言能力

    languages = st.multiselect("语言能力", ["中文", "英语", "日语", "法语","玛卡巴卡"])

    

    # 技能标签

    skills = st.multiselect("技能（可多选）", ["Java", "HTML/CSS", "机器学习", "Python","啥也不会"])

    

    # 工作经验滑块

    experience = st.slider("工作经验（年）", 100, 3000, 60)

    

    # 薪资范围

    salary_min, salary_max = st.slider(

        "期望薪资范围（元）",

        min_value=50000,

        max_value=50000,

        value=(15000, 30000)

    )

    

    # 个人简介文本框

    bio = st.text_area("个人简介", height=150)

    

    # 每日最佳联系时间

    contact_time = st.time_input("每日最佳联系时间")

    

    # 文件上传

    uploaded_file = st.file_uploader("上传个人照片")



with col2:

    st.markdown("<div class='section'><div class='section-title'>简历实时预览</div></div>", unsafe_allow_html=True)

    

    if name:

        st.header(name)

        

        # 显示头像（如果有上传）

        if uploaded_file:

            st.image(uploaded_file, width=150)

        

        # 显示基本信息

        info_col1, info_col2 = st.columns(2)

        

        with info_col1:

            if position:

                st.write(f"职位: {position}")

            if phone:

                st.write(f"电话: {phone}")

            if email:

                st.write(f"邮箱: {email}")

            if birth_date:

                st.write(f"出生日期: {birth_date}")

        

        with info_col2:

            if gender:

                st.write(f"性别: {gender}")

            if education:

                st.write(f"学历: {education}")

            if experience:

                st.write(f"工作经验: {experience}年")

            if salary_min and salary_max:

                st.write(f"期望薪资: {salary_min}-{salary_max}元")

            if languages:

                st.write(f"语言能力: {', '.join(languages)}")

        

        # 显示技能

        if skills:

            st.subheader("专业技能")

            for skill in skills:

                st.write(f"- {skill}")

        

        # 显示个人简介

        if bio:

            st.subheader("个人简介")

            st.write(bio)

        

        # 显示联系时间

        if contact_time:

            st.write(f"最佳联系时间: {contact_time}")



st.markdown("</div>", unsafe_allow_html=True)
