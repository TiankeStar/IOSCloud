<template>
  <div class="login-page">
    <!-- Background blobs -->
    <div class="bg-shape shape-1"></div>
    <div class="bg-shape shape-2"></div>
    <div class="bg-shape shape-3"></div>

    <div class="login-wrapper fade-in-up">
      <div class="login-card glass-panel">
        <!-- Left: Welcome -->
        <div class="login-welcome">
          <img src="/tubiao.jpg" alt="Logo" class="welcome-image">
          <h2 class="welcome-brand gradient-text">进销存管理系统</h2>
          <p class="welcome-desc">高效的进销存一体化管理平台</p>
        </div>

        <!-- Right: Form -->
        <div class="login-form-section">
          <h1 class="form-title gradient-text">
            {{ isRegister ? '创建账号' : '欢迎回来' }}
          </h1>
          <p class="form-subtitle">
            {{ isRegister ? '注册一个新账号以开始使用' : '请登录您的账号' }}
          </p>

          <el-form
            :model="form"
            ref="formRef"
            :rules="rules"
            label-width="0"
            class="login-form"
            @keyup.enter="handleSubmit"
          >
            <el-form-item v-if="isRegister" prop="name">
              <el-input
                v-model="form.name"
                placeholder="请输入姓名"
                :prefix-icon="ElementIcons.User"
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item prop="username">
              <el-input
                v-model="form.username"
                placeholder="请输入用户名"
                :prefix-icon="ElementIcons.User"
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item prop="password">
              <el-input
                v-model="form.password"
                type="password"
                placeholder="请输入密码"
                :prefix-icon="ElementIcons.Lock"
                show-password
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item v-if="isRegister" prop="confirmPassword">
              <el-input
                v-model="form.confirmPassword"
                type="password"
                placeholder="请确认密码"
                :prefix-icon="ElementIcons.Lock"
                show-password
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item v-if="isRegister" prop="phone">
              <el-input
                v-model="form.phone"
                placeholder="请输入手机号"
                :prefix-icon="ElementIcons.Phone"
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item v-if="isRegister" prop="department">
              <el-input
                v-model="form.department"
                placeholder="请输入部门"
                :prefix-icon="ElementIcons.OfficeBuilding"
                class="glass-input"
                size="large"
              />
            </el-form-item>

            <el-form-item>
              <el-button
                class="glass-btn-primary login-submit-btn"
                @click="handleSubmit"
                :loading="loading"
                size="large"
              >
                {{ loading ? '处理中...' : (isRegister ? '注册' : '立即登录') }}
              </el-button>
            </el-form-item>

            <el-form-item class="toggle-item">
              <span class="toggle-link" @click="toggleMode">
                {{ isRegister ? '已有账号？去登录' : '没有账号？去注册' }}
              </span>
            </el-form-item>
          </el-form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import * as ElementIcons from '@element-plus/icons-vue'
import { auth } from '../utils/api'

const emit = defineEmits(['login'])

const isRegister = ref(false)
const loading = ref(false)
const formRef = ref(null)

const form = ref({
  username: '',
  password: '',
  name: '',
  confirmPassword: '',
  phone: '',
  department: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== form.value.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const rules = reactive({
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度为3-20个字符', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, max: 20, message: '密码长度为6-20个字符', trigger: 'blur' }
  ],
  name: [
    { required: true, message: '请输入姓名', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ],
  phone: [
    { required: true, message: '请输入手机号', trigger: 'blur' },
    { pattern: /^1[3-9]\d{9}$/, message: '请输入正确的手机号', trigger: 'blur' }
  ]
})

const toggleMode = () => {
  isRegister.value = !isRegister.value
  formRef.value?.resetFields()
}

const handleSubmit = async () => {
  try {
    await formRef.value.validate()

    loading.value = true

    if (isRegister.value) {
      const response = await auth.register({
        username: form.value.username,
        password: form.value.password,
        name: form.value.name,
        phone: form.value.phone,
        department: form.value.department
      })
      if (response.code === 200) {
        alert('注册成功，请登录')
        toggleMode()
      } else {
        alert(response.message || '注册失败')
      }
    } else {
      const response = await auth.login(form.value)
      if (response.code === 200) {
        emit('login', response.data)
      } else {
        alert(response.message || '登录失败')
      }
    }
  } catch (error) {
    if (error instanceof Error) {
      console.error('验证失败:', error.message)
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
/* =========== Page Background =========== */
.login-page {
  min-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
  background: transparent;
}

.bg-shape {
  position: absolute;
  border-radius: 50%;
  filter: blur(120px);
  z-index: 0;
  opacity: 0.45;
  animation: float 18s ease-in-out infinite;
}
.shape-1 {
  top: -15%; left: -5%;
  width: 600px; height: 600px;
  background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);
}
.shape-2 {
  bottom: -15%; right: -10%;
  width: 700px; height: 700px;
  background: linear-gradient(135deg, #c2e9fb 0%, #a1c4fd 100%);
  animation-delay: -5s;
}
.shape-3 {
  top: 35%; left: 50%;
  width: 500px; height: 500px;
  background: linear-gradient(135deg, #fbc2eb 0%, #e6dee9 100%);
  animation-delay: -10s;
}

@keyframes float {
  0%   { transform: translate(0, 0) scale(1); }
  33%  { transform: translate(40px, -60px) scale(1.1); }
  66%  { transform: translate(-30px, 30px) scale(0.9); }
  100% { transform: translate(0, 0) scale(1); }
}

/* =========== Login Wrapper =========== */
.login-wrapper {
  position: relative;
  z-index: 1;
  width: 100%;
  max-width: 820px;
  padding: 20px;
}

.login-card {
  display: flex;
  overflow: hidden;
  min-height: 500px;
}

/* =========== Left: Welcome =========== */
.login-welcome {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 48px 32px;
  background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
}

.welcome-image {
  width: 80px;
  height: 80px;
  border-radius: 20px;
  object-fit: cover;
  margin-bottom: 24px;
}

.welcome-brand {
  font-size: 22px;
  font-weight: 800;
  margin: 0 0 8px 0;
}

.welcome-desc {
  font-size: 14px;
  color: #6b7280;
  margin: 0;
  font-weight: 500;
}

/* =========== Right: Form =========== */
.login-form-section {
  flex: 1.2;
  padding: 48px 40px;
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.15) 0%, rgba(255, 255, 255, 0.35) 100%);
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.form-title {
  font-size: 26px;
  font-weight: 800;
  margin: 0 0 4px 0;
  text-align: center;
}

.form-subtitle {
  font-size: 14px;
  color: #6b7280;
  margin: 0 0 28px 0;
  text-align: center;
  font-weight: 500;
}

.login-form .el-form-item {
  margin-bottom: 18px;
}

.login-submit-btn {
  width: 100%;
  height: 48px !important;
  font-size: 16px !important;
  border-radius: 14px !important;
}

.toggle-item {
  margin-bottom: 0 !important;
}

.toggle-link {
  display: block;
  text-align: center;
  color: #667eea;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  margin: 0 auto;
  transition: color 0.3s;
}
.toggle-link:hover {
  color: #4f46e5;
}

/* =========== Responsive =========== */
@media (max-width: 700px) {
  .login-card {
    flex-direction: column;
  }
  .login-welcome {
    padding: 32px 24px;
  }
  .login-form-section {
    padding: 32px 24px;
  }
  .welcome-icon {
    width: 60px;
    height: 60px;
    border-radius: 16px;
  }
}
</style>
