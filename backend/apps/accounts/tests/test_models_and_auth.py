from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from django.urls import reverse

from apps.accounts.models import Role, CitizenProfile, BusinessProfile
from apps.core.models import TimeStampedModel, SoftDeletableModel
from apps.municipalities.models import Municipality, Ward

User = get_user_model()


class UserModelTests(TestCase):
    def test_create_user_with_email(self):
        user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        self.assertEqual(user.email, "test@example.com")
        self.assertEqual(user.role, Role.CITIZEN)
        self.assertFalse(user.is_verified)
        self.assertTrue(user.check_password("SecurePass123!"))

    def test_create_superuser(self):
        admin = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="AdminPass123!",
        )
        self.assertEqual(admin.role, Role.CITIZEN)
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)

    def test_default_role_is_citizen(self):
        user = User.objects.create_user(
            username="newuser",
            email="new@example.com",
            password="TestPass123!",
        )
        self.assertEqual(user.role, Role.CITIZEN)

    def test_email_is_unique(self):
        User.objects.create_user(
            username="user1",
            email="dupe@example.com",
            password="Pass1234!",
        )
        with self.assertRaises(Exception):
            User.objects.create_user(
                username="user2",
                email="dupe@example.com",
                password="Pass1234!",
            )

    def test_role_choices(self):
        valid_roles = [Role.CITIZEN, Role.BUSINESS_OWNER, Role.MUNICIPAL_OFFICER,
                       Role.DEPARTMENT_ADMIN, Role.MUNICIPAL_ADMIN]
        self.assertEqual(len(Role.choices), 5)
        for role in valid_roles:
            self.assertIn(role, dict(Role.choices))


class ProfileModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="citizen1",
            email="citizen@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        self.muni = Municipality.objects.create(
            name="Test Municipality",
            code="TM-001",
            country="Testland",
            state_province="Test Province",
            city="Test City",
            population=100000,
            area_km2=100.0,
        )
        self.ward = Ward.objects.create(
            municipality=self.muni,
            name="Ward 1",
            code="W-001",
            ward_number=1,
        )

    def test_citizen_profile_creation(self):
        profile = CitizenProfile.objects.create(
            user=self.user,
            first_name="John",
            last_name="Doe",
            date_of_birth="1990-01-01",
            gender="Male",
            address="123 Test Street",
            ward=self.ward,
            national_id="NID-12345",
        )
        self.assertEqual(str(profile), "John Doe")
        self.assertEqual(profile.user, self.user)

    def test_citizen_profile_national_id_unique(self):
        CitizenProfile.objects.create(
            user=self.user,
            first_name="John",
            last_name="Doe",
            date_of_birth="1990-01-01",
            gender="Male",
            address="123 Test Street",
            national_id="UNIQUE-001",
        )
        other_user = User.objects.create_user(
            username="citizen2",
            email="citizen2@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        with self.assertRaises(Exception):
            CitizenProfile.objects.create(
                user=other_user,
                first_name="Jane",
                last_name="Doe",
                date_of_birth="1992-01-01",
                gender="Female",
                address="456 Other Street",
                national_id="UNIQUE-001",
            )

    def test_business_profile_creation(self):
        biz_user = User.objects.create_user(
            username="bizowner",
            email="biz@example.com",
            password="SecurePass123!",
            role=Role.BUSINESS_OWNER,
        )
        profile = BusinessProfile.objects.create(
            user=biz_user,
            business_name="Test Business Ltd",
            registration_no="REG-001",
            business_type="Retail",
            registered_address="789 Business Ave",
            ward=self.ward,
            tax_id="TAX-001",
            contact_person="Jane Smith",
        )
        self.assertEqual(str(profile), "Test Business Ltd")
        self.assertEqual(profile.user, biz_user)

    def test_business_profile_registration_no_unique(self):
        biz_user1 = User.objects.create_user(
            username="biz1",
            email="biz1@example.com",
            password="SecurePass123!",
            role=Role.BUSINESS_OWNER,
        )
        BusinessProfile.objects.create(
            user=biz_user1,
            business_name="Biz 1",
            registration_no="UNIQUE-REG",
            business_type="Type A",
            registered_address="Address 1",
            contact_person="Person 1",
        )
        biz_user2 = User.objects.create_user(
            username="biz2",
            email="biz2@example.com",
            password="SecurePass123!",
            role=Role.BUSINESS_OWNER,
        )
        with self.assertRaises(Exception):
            BusinessProfile.objects.create(
                user=biz_user2,
                business_name="Biz 2",
                registration_no="UNIQUE-REG",
                business_type="Type B",
                registered_address="Address 2",
                contact_person="Person 2",
            )


class AuthAPITests(APITestCase):
    def setUp(self):
        self.register_url = reverse("accounts:auth-register")
        self.login_url = reverse("accounts:auth-login")
        self.me_url = reverse("accounts:auth-me")
        self.profile_url = reverse("accounts:auth-profile")
        self.refresh_url = reverse("accounts:token_refresh")
        self.muni = Municipality.objects.create(
            name="Demo Municipality",
            code="DM-001",
            country="Demo",
            state_province="Demo",
            city="Demo",
        )

    def test_register_citizen_success(self):
        data = {
            "username": "newcitizen",
            "email": "newcitizen@example.com",
            "password": "SecurePass123!",
            "password2": "SecurePass123!",
            "role": Role.CITIZEN,
            "phone": "+1234567890",
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertIn("user", response.data)
        self.assertEqual(response.data["user"]["role"], Role.CITIZEN)
        self.assertEqual(response.data["user"]["email"], "newcitizen@example.com")

    def test_register_business_owner_success(self):
        data = {
            "username": "newbiz",
            "email": "newbiz@example.com",
            "password": "SecurePass123!",
            "password2": "SecurePass123!",
            "role": Role.BUSINESS_OWNER,
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["user"]["role"], Role.BUSINESS_OWNER)

    def test_register_password_mismatch(self):
        data = {
            "username": "baduser",
            "email": "bad@example.com",
            "password": "SecurePass123!",
            "password2": "WrongPass456!",
            "role": Role.CITIZEN,
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("password2", response.data)

    def test_register_short_password(self):
        data = {
            "username": "shortpass",
            "email": "short@example.com",
            "password": "123",
            "password2": "123",
            "role": Role.CITIZEN,
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_register_invalid_role_self_service(self):
        data = {
            "username": "hacker",
            "email": "hacker@example.com",
            "password": "SecurePass123!",
            "password2": "SecurePass123!",
            "role": Role.MUNICIPAL_ADMIN,
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_register_duplicate_email(self):
        User.objects.create_user(
            username="existing",
            email="existing@example.com",
            password="SecurePass123!",
        )
        data = {
            "username": "newuser",
            "email": "existing@example.com",
            "password": "SecurePass123!",
            "password2": "SecurePass123!",
            "role": Role.CITIZEN,
        }
        response = self.client.post(self.register_url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_login_success(self):
        User.objects.create_user(
            username="loginuser",
            email="login@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        data = {"email": "login@example.com", "password": "SecurePass123!"}
        response = self.client.post(self.login_url, data, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertIn("user", response.data)

    def test_login_wrong_password(self):
        User.objects.create_user(
            username="wrongpass",
            email="wrong@example.com",
            password="CorrectPass123!",
        )
        data = {"email": "wrong@example.com", "password": "WrongPass456!"}
        response = self.client.post(self.login_url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_login_nonexistent_email(self):
        data = {"email": "nobody@example.com", "password": "SomePass123!"}
        response = self.client.post(self.login_url, data, format="json")
        self.assertEqual(response.status_code, 400)

    def test_me_authenticated(self):
        user = User.objects.create_user(
            username="meuser",
            email="me@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        self.client.force_authenticate(user=user)
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["email"], "me@example.com")
        self.assertEqual(response.data["username"], "meuser")

    def test_me_unauthenticated(self):
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, 401)

    def test_token_refresh(self):
        login_data = {
            "username": "refreshuser",
            "email": "refresh@example.com",
            "password": "SecurePass123!",
            "role": Role.CITIZEN,
        }
        register_resp = self.client.post(self.register_url, login_data, format="json")
        refresh_token = register_resp.data["refresh"]
        response = self.client.post(self.refresh_url, {"refresh": refresh_token}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertIn("access", response.data)

    def test_profile_get_citizen(self):
        user = User.objects.create_user(
            username="profileuser",
            email="profile@example.com",
            password="SecurePass123!",
            role=Role.CITIZEN,
        )
        self.client.force_authenticate(user=user)
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, 200)

    def test_profile_get_officer_returns_404(self):
        user = User.objects.create_user(
            username="officer",
            email="officer@example.com",
            password="SecurePass123!",
            role=Role.MUNICIPAL_OFFICER,
        )
        self.client.force_authenticate(user=user)
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, 404)


class MunicipalityModelTests(TestCase):
    def setUp(self):
        self.muni = Municipality.objects.create(
            name="Sample City",
            code="SC-001",
            country="Indiland",
            state_province="Central",
            city="Sample",
            population=50000,
            area_km2=50.5,
            mayor_name="Mayor Bob",
        )

    def test_municipality_creation(self):
        self.assertEqual(str(self.muni.name), "Sample City")
        self.assertTrue(self.muni.is_active)
        self.assertFalse(self.muni.is_deleted)

    def test_municipality_soft_delete(self):
        self.muni.soft_delete()
        self.assertTrue(self.muni.is_deleted)
        self.assertIsNotNone(self.muni.deleted_at)
        m = Municipality.objects.get(pk=self.muni.pk)
        self.assertTrue(m.is_deleted)

    def test_ward_within_municipality(self):
        ward = Ward.objects.create(
            municipality=self.muni,
            name="Central Ward",
            code="CW-01",
            ward_number=1,
            population=10000,
        )
        self.assertEqual(ward.municipality, self.muni)
        self.assertIn(ward, self.muni.wards.all())

    def test_ward_code_unique_within_muni(self):
        Ward.objects.create(
            municipality=self.muni,
            name="Ward A",
            code="SHARED",
            ward_number=1,
        )
        with self.assertRaises(Exception):
            Ward.objects.create(
                municipality=self.muni,
                name="Ward B",
                code="SHARED",
                ward_number=2,
            )

    def test_ward_code_same_across_munis_ok(self):
        muni2 = Municipality.objects.create(
            name="Other City",
            code="OC-001",
            country="Indiland",
            state_province="Northern",
            city="Other",
        )
        Ward.objects.create(
            municipality=self.muni,
            name="Ward X",
            code="SAME-CODE",
            ward_number=1,
        )
        ward2 = Ward.objects.create(
            municipality=muni2,
            name="Ward Y",
            code="SAME-CODE",
            ward_number=1,
        )
        self.assertEqual(ward2.code, "SAME-CODE")
