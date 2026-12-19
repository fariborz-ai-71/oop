# -*- coding: utf-8 -*-
"""
راهنمای جامع شی‌گرایی (Object-Oriented Programming یا OOP) در پایتون
====================================================================

این فایل یک آموزش مرحله‌به‌مرحله است؛ از مفهوم کلاس و شیء شروع می‌کند و
تا مباحث پیشرفته‌تری مثل وراثت چندگانه، MRO، کلاس انتزاعی، Protocol،
Descriptor، Dataclass، الگوهای طراحی و اصول SOLID پیش می‌رود.

روش استفاده:
    1) فایل را با نام python_oop_fa.py ذخیره کنید.
    2) با Python 3.10 یا جدیدتر اجرا کنید:
           python python_oop_fa.py
    3) برای یادگیری بهتر، مثال‌ها را تغییر دهید و دوباره اجرا کنید.

نکته:
    همه مثال‌ها با کتابخانه استاندارد پایتون نوشته شده‌اند و به نصب پکیج
    خارجی نیاز ندارند. بعضی کلاس‌ها صرفاً برای نمایش یک مفهوم مستقل هستند.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from decimal import Decimal
from math import pi
from typing import Protocol, runtime_checkable


# ============================================================================
# بخش ۰ ــ قبل از شی‌گرایی: چرا اصلاً به OOP نیاز داریم؟
# ============================================================================
# در برنامه‌نویسی رویه‌ای (Procedural)، معمولاً داده‌ها و توابع جدا از هم
# نگهداری می‌شوند. برای مثال، موجودی حساب یک متغیر است و واریز/برداشت
# توابعی هستند که آن متغیر را تغییر می‌دهند.
#
# در برنامه‌نویسی شی‌گرا، داده‌های مرتبط و رفتارهایی که روی آن داده‌ها انجام
# می‌شوند داخل یک واحد به نام «کلاس» قرار می‌گیرند. از روی کلاس می‌توان
# نمونه‌هایی به نام «شیء» ساخت.
#
# هدف OOP فقط استفاده از class نیست؛ هدف اصلی سازمان‌دهی بهتر کد، کاهش
# وابستگی‌ها، استفاده مجدد از منطق و ساده‌تر شدن نگهداری برنامه است.

def procedural_deposit(balance: float, amount: float) -> float:
    """یک مثال ساده به سبک رویه‌ای: مقدار جدید موجودی را برمی‌گرداند."""
    if amount <= 0:
        raise ValueError("مبلغ واریز باید بیشتر از صفر باشد.")
    return balance + amount


# ============================================================================
# بخش ۱ ــ کلاس (Class) و شیء (Object)
# ============================================================================
# کلاس مثل نقشه یا قالب ساخت یک موجودیت است.
# شیء نمونه‌ای واقعی است که بر اساس آن قالب ساخته می‌شود.
#
# در مثال زیر:
#   - Person نام کلاس است.
#   - person1 و person2 دو شیء مستقل از این کلاس هستند.
#   - name و age ویژگی (Attribute) یا داده‌های شیء هستند.

class Person:
    """قالبی برای ساخت اشخاص."""

    pass


person1 = Person()
person2 = Person()

# می‌توان ویژگی‌ها را بعد از ساخت شیء نیز به آن اضافه کرد؛
# اما معمولاً بهتر است ویژگی‌های اصلی در __init__ تعریف شوند.
person1.name = "Sara"
person1.age = 28

person2.name = "Amir"
person2.age = 32


# ============================================================================
# بخش ۲ ــ متد سازنده __init__ و پارامتر self
# ============================================================================
# __init__ متدی ویژه است که هنگام ساخته‌شدن هر نمونه اجرا می‌شود.
# از آن برای مقداردهی اولیه ویژگی‌های شیء استفاده می‌کنیم.
#
# self یک قرارداد نام‌گذاری در پایتون است و به «همین نمونه فعلی» اشاره می‌کند.
# وقتی می‌نویسیم student1.say_hello()، پایتون نمونه student1 را خودکار
# به‌عنوان آرگومان اول متد ارسال می‌کند.
#
# self کلمه کلیدی رزروشده نیست، اما همیشه باید همین نام قراردادی را به کار برد.

class Student:
    def __init__(self, name: str, grade: float) -> None:
        self.name = name
        self.grade = grade

    def introduce(self) -> str:
        return f"من {self.name} هستم و نمره‌ام {self.grade} است."


# ============================================================================
# بخش ۳ ــ ویژگی نمونه (Instance Attribute) و ویژگی کلاس (Class Attribute)
# ============================================================================
# ویژگی نمونه متعلق به هر شیء است و ممکن است در نمونه‌های مختلف مقدار متفاوتی
# داشته باشد؛ مانند name در کلاس Employee.
#
# ویژگی کلاس در خود کلاس تعریف می‌شود و به‌صورت مشترک در نمونه‌ها قابل دسترسی
# است؛ مانند company در مثال زیر.
#
# اگر ویژگی هم‌نامی روی نمونه ساخته شود، آن ویژگی نمونه‌ای، ویژگی کلاس را
# برای همان نمونه می‌پوشاند (shadowing). برای داده‌های مشترک از ویژگی کلاس
# استفاده کنید؛ برای داده‌های مستقل هر شیء از ویژگی نمونه.

class Employee:
    company = "Example Company"  # ویژگی کلاس

    def __init__(self, name: str, salary: int) -> None:
        self.name = name          # ویژگی نمونه
        self.salary = salary      # ویژگی نمونه


# ============================================================================
# بخش ۴ ــ انواع متد: Instance Method، Class Method و Static Method
# ============================================================================
# ۱) متد نمونه:
#    اولین آرگومان آن self است و به اطلاعات همان شیء دسترسی دارد.
#
# ۲) متد کلاس:
#    با دکوراتور @classmethod تعریف می‌شود و اولین آرگومان آن cls است.
#    cls به خود کلاس اشاره می‌کند. برای ساخت سازنده‌های جایگزین (factory
#    constructor) یا کار با ویژگی‌های کلاس مناسب است.
#
# ۳) متد ایستا:
#    با @staticmethod تعریف می‌شود و self یا cls را خودکار دریافت نمی‌کند.
#    وقتی تابع از نظر مفهومی به کلاس تعلق دارد اما به وضعیت نمونه/کلاس
#    احتیاج ندارد، گزینه مناسبی است.

class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    def to_fahrenheit(self) -> float:
        """متد نمونه؛ به دمای همین شیء دسترسی دارد."""
        return (self.celsius * 9 / 5) + 32

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> Temperature:
        """سازنده جایگزین؛ از فارنهایت یک نمونه می‌سازد."""
        celsius = (fahrenheit - 32) * 5 / 9
        return cls(celsius)

    @staticmethod
    def is_valid_celsius(value: float) -> bool:
        """ابزار کمکی مستقل از وضعیت شیء و کلاس."""
        return value >= -273.15


# ============================================================================
# بخش ۵ ــ کپسوله‌سازی (Encapsulation) و سطح دسترسی در پایتون
# ============================================================================
# کپسوله‌سازی یعنی جزئیات داخلی یک شیء را کنترل کنیم و دسترسی به داده‌ها را
# از یک مسیر مشخص و قابل اعتبارسنجی انجام دهیم.
#
# پایتون مثل بعضی زبان‌ها private/protected واقعی ندارد؛ بیشتر از قرارداد
# نام‌گذاری استفاده می‌کند:
#   name       : عمومی (Public)
#   _name      : داخلی/محافظت‌شده به‌صورت قراردادی (Non-public)
#   __name     : تغییرنام نام (Name Mangling)، نه محرمانگی کامل
#
# از __name نباید به‌عنوان راهکار امنیتی استفاده کرد. این مکانیزم صرفاً برای
# جلوگیری از برخورد ناخواسته نام‌ها، به‌ویژه در وراثت، مفید است.

class BankAccountBasic:
    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner = owner
        self._balance = balance
        self.__internal_code = "ACCT-INTERNAL"

    def get_balance(self) -> float:
        """یک رابط عمومی برای مشاهده موجودی."""
        return self._balance

    def _audit(self) -> str:
        """متد داخلی؛ استفاده مستقیم از آن خارج کلاس توصیه نمی‌شود."""
        return f"ثبت رویداد برای {self.owner}"

    def internal_code_for_demo(self) -> str:
        """دسترسی کنترل‌شده به داده‌ای که نام‌گذاری خصوصی‌نما دارد."""
        return self.__internal_code


# ============================================================================
# بخش ۶ ــ Property: کنترل خواندن و نوشتن ویژگی‌ها
# ============================================================================
# @property اجازه می‌دهد یک متد را مانند ویژگی بخوانیم.
# با setter می‌توان هنگام تغییر مقدار، اعتبارسنجی انجام داد.
# مزیت مهم این روش این است که رابط استفاده از کلاس ساده می‌ماند:
#     product.price
# و لازم نیست مصرف‌کننده کلاس از متدهای get_price/set_price استفاده کند.
#
# بهتر است تا حد امکان از property برای حفظ invariant یا شرط همیشگی کلاس
# استفاده کنیم؛ نه اینکه برای هر ویژگی ساده بی‌دلیل getter/setter بسازیم.

class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price  # این انتساب، setter را اجرا می‌کند.

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        if value < 0:
            raise ValueError("قیمت نمی‌تواند منفی باشد.")
        self._price = float(value)

    @property
    def price_with_tax(self) -> float:
        """یک ویژگی محاسباتی فقط‌خواندنی."""
        return self._price * 1.09


# ============================================================================
# بخش ۷ ــ وراثت (Inheritance): استفاده مجدد و تخصصی‌سازی کلاس‌ها
# ============================================================================
# وراثت یعنی یک کلاس (فرزند/زیرکلاس) ویژگی‌ها و رفتارهای کلاس دیگر
# (والد/ابرکلاس) را به ارث ببرد.
#
# شکل ساده:
#     class Child(Parent):
#         ...
#
# وراثت زمانی مناسب است که رابطه واقعی «هست یک» (is-a) وجود داشته باشد.
# مثلاً Dog یک Animal است. اما Car یک Engine نیست؛ خودرو «دارای» موتور است
# و برای آن معمولاً ترکیب (Composition) مناسب‌تر است.

class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def eat(self) -> str:
        return f"{self.name} در حال غذا خوردن است."


class Dog(Animal):
    def bark(self) -> str:
        return f"{self.name} می‌گوید: هاپ هاپ!"


# ============================================================================
# بخش ۸ ــ بازنویسی متد (Method Overriding) و تابع super()
# ============================================================================
# اگر کلاس فرزند متدی با همان نام متد والد تعریف کند، پیاده‌سازی فرزند
# جایگزین رفتار به‌ارث‌رسیده می‌شود؛ به این کار overriding می‌گویند.
#
# super() امکان فراخوانی پیاده‌سازی کلاس والد بعدی در ترتیب حل متدها را می‌دهد.
# در وراثت چندگانه، super() الزاماً به معنی «والد مستقیم» نیست؛ از MRO پیروی
# می‌کند. این نکته در بخش MRO دقیق‌تر توضیح داده شده است.

class Vehicle:
    def __init__(self, brand: str) -> None:
        self.brand = brand

    def describe(self) -> str:
        return f"وسیله نقلیه از برند {self.brand}"


class Car(Vehicle):
    def __init__(self, brand: str, doors: int) -> None:
        super().__init__(brand)
        self.doors = doors

    def describe(self) -> str:
        parent_description = super().describe()
        return f"{parent_description} و دارای {self.doors} در است."


# ============================================================================
# بخش ۹ ــ انواع رایج وراثت
# ============================================================================
# وراثت تک‌گانه (Single): یک فرزند از یک والد ارث می‌برد.
# وراثت چندسطحی (Multilevel): زنجیره‌ای از والد و فرزند تشکیل می‌شود.
# وراثت سلسله‌مراتبی (Hierarchical): چند فرزند از یک والد ارث می‌برند.
# وراثت چندگانه (Multiple): یک کلاس از بیش از یک والد ارث می‌برد.
#
# مثال‌های قبلی وراثت تک‌گانه بودند. در مثال زیر، وراثت چندسطحی را می‌بینیم.

class LivingThing:
    def breathe(self) -> str:
        return "تنفس"


class Mammal(LivingThing):
    def feed_babies(self) -> str:
        return "تغذیه نوزاد با شیر"


class Human(Mammal):
    def speak(self) -> str:
        return "صحبت کردن"


# ============================================================================
# بخش ۱۰ ــ چندریختی (Polymorphism) و Duck Typing
# ============================================================================
# چندریختی یعنی بتوانیم با اشیای متفاوت از طریق یک رابط مشترک کار کنیم.
# در پایتون، لازم نیست حتماً همه کلاس‌ها از یک والد مشترک ارث برده باشند.
# اگر شیء رفتار مورد انتظار را داشته باشد، معمولاً کافی است.
#
# به این رویکرد Duck Typing می‌گویند؛ با این ایده که «اگر مثل اردک راه می‌رود
# و مثل اردک صدا می‌کند، در این کاربرد می‌توان آن را اردک در نظر گرفت».
#
# تابع زیر هر شیئی را می‌پذیرد که متد make_sound داشته باشد.

class Cat:
    def make_sound(self) -> str:
        return "میو"


class Cow:
    def make_sound(self) -> str:
        return "مااا"


def make_animal_sound(animal: object) -> str:
    """نمونه ساده Duck Typing؛ قرارداد رفتاری در زمان اجرا بررسی می‌شود."""
    sound_method = getattr(animal, "make_sound", None)
    if not callable(sound_method):
        raise TypeError("شیء ورودی باید متد make_sound داشته باشد.")
    return sound_method()


# ============================================================================
# بخش ۱۱ ــ کلاس انتزاعی (Abstract Base Class یا ABC)
# ============================================================================
# کلاس انتزاعی قراردادی رسمی‌تر برای کلاس‌های فرزند ایجاد می‌کند.
# با ارث‌بری از ABC و استفاده از @abstractmethod می‌توان مشخص کرد که کلاس
# فرزند حتماً باید متدهای موردنیاز را پیاده‌سازی کند.
#
# خود کلاس دارای متد انتزاعی تا زمانی که همه متدهای انتزاعی پیاده‌سازی نشده‌اند
# قابل نمونه‌سازی نیست.
#
# چه زمانی ABC مفید است؟
#   - وقتی چند پیاده‌سازی مختلف باید یک رابط مشخص داشته باشند.
#   - وقتی می‌خواهیم خطاهای پیاده‌سازی ناقص زودتر مشخص شوند.
#   - وقتی صرفاً Duck Typing آزاد برای پروژه کافی نیست.

class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        """هر شکل باید مساحت خود را محاسبه کند."""
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if radius < 0:
            raise ValueError("شعاع نمی‌تواند منفی باشد.")
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if width < 0 or height < 0:
            raise ValueError("ابعاد نمی‌توانند منفی باشند.")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


# ============================================================================
# بخش ۱۲ ــ وراثت چندگانه (Multiple Inheritance) و MRO
# ============================================================================
# پایتون اجازه می‌دهد یک کلاس چند والد داشته باشد:
#     class C(A, B):
#         ...
#
# اگر چند کلاس متدی هم‌نام داشته باشند، پایتون از الگوریتم MRO یا
# Method Resolution Order برای تعیین ترتیب جست‌وجو استفاده می‌کند.
# ترتیب را می‌توان با ClassName.mro() یا ClassName.__mro__ دید.
#
# super() در این ساختار به کلاس بعدی در MRO می‌رود، نه لزوماً به نام یک والد
# خاص. در طراحی زنجیره‌های چندگانه، متدها باید تا حد امکان cooperative باشند؛
# یعنی super() را درست و سازگار به کار ببرند.

class A:
    def action(self) -> str:
        return "A"


class B(A):
    def action(self) -> str:
        return "B -> " + super().action()


class C(A):
    def action(self) -> str:
        return "C -> " + super().action()


class D(B, C):
    def action(self) -> str:
        return "D -> " + super().action()


# ============================================================================
# بخش ۱۳ ــ ترکیب (Composition) و تجمیع (Aggregation)
# ============================================================================
# ترکیب و تجمیع هر دو رابطه «دارا بودن» (has-a) را مدل می‌کنند و جایگزین
# مناسبی برای وراثتِ نامناسب هستند.
#
# Composition:
#   شیء اصلی، اجزای خود را می‌سازد/مدیریت می‌کند و چرخه عمر آن‌ها معمولاً
#   به شیء اصلی وابسته است.
#
# Aggregation:
#   شیء اصلی از یک شیء موجود استفاده می‌کند، اما مالکیت انحصاری آن را ندارد.
#   نمونه‌ای از این حالت می‌تواند تیمی باشد که بازیکنان از قبل ساخته شده‌اند.
#
# در پایتون تفاوت این دو معمولاً یک قرارداد طراحی است و با کلمه کلیدی خاصی
# enforce نمی‌شود.

class Engine:
    def start(self) -> str:
        return "موتور روشن شد."


class VehicleWithEngine:
    def __init__(self) -> None:
        # نمونه‌ای ساده از Composition؛ خودرو موتور موردنیازش را می‌سازد.
        self.engine = Engine()

    def start(self) -> str:
        return self.engine.start()


class Player:
    def __init__(self, name: str) -> None:
        self.name = name


class Team:
    def __init__(self, name: str, players: list[Player]) -> None:
        # نمونه‌ای از Aggregation؛ بازیکنان بیرون از تیم نیز ساخته شده‌اند.
        self.name = name
        self.players = players


# ============================================================================
# بخش ۱۴ ــ متدهای ویژه (Dunder / Magic Methods)
# ============================================================================
# متدهایی با دو زیرخط در ابتدا و انتها، پروتکل‌های داخلی پایتون را پیاده‌سازی
# می‌کنند. به آن‌ها dunder می‌گویند (Double UNDERscore).
#
# چند مورد پرکاربرد:
#   __init__  : مقداردهی اولیه نمونه
#   __str__   : نمایش خوانا برای کاربر با str()
#   __repr__  : نمایش مناسب توسعه‌دهنده با repr()
#   __len__   : پشتیبانی از len()
#   __eq__    : عملگر ==
#   __lt__    : عملگر <
#   __add__   : عملگر +
#   __iter__  : امکان پیمایش
#   __enter__ و __exit__ : پشتیبانی از with
#
# بهتر است رفتار این متدها با انتظار رایج پایتون سازگار باشد.

class Book:
    def __init__(self, title: str, pages: int) -> None:
        self.title = title
        self.pages = pages

    def __str__(self) -> str:
        return f"{self.title} ({self.pages} صفحه)"

    def __repr__(self) -> str:
        return f"Book(title={self.title!r}, pages={self.pages!r})"

    def __len__(self) -> int:
        return self.pages

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.pages == other.pages


class Vector2D:
    """یک بردار دوبعدی برای نمایش overload کردن عملگر +."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __add__(self, other: object) -> Vector2D:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __repr__(self) -> str:
        return f"Vector2D(x={self.x}, y={self.y})"


# ============================================================================
# بخش ۱۵ ــ ساخت Context Manager با __enter__ و __exit__
# ============================================================================
# Context Manager همان ساختاری است که با دستور with استفاده می‌شود.
# مثال شناخته‌شده آن باز کردن فایل است:
#     with open("file.txt") as file:
#         ...
#
# مزیت اصلی این الگو مدیریت مطمئن منابع و اجرای پاک‌سازی حتی در صورت رخ دادن
# خطا است. در این مثال، یک منبع فرضی را باز و بسته می‌کنیم.
#
# مقدار بازگشتی __exit__:
#   - False یا None: خطای داخل with سرکوب نمی‌شود.
#   - True: خطا سرکوب می‌شود (معمولاً نباید بی‌دلیل این کار را کرد).

class ManagedResource:
    def __enter__(self) -> ManagedResource:
        print("منبع باز شد.")
        return self

    def use(self) -> None:
        print("از منبع استفاده شد.")

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        print("منبع بسته شد.")
        return False


# ============================================================================
# بخش ۱۶ ــ Dataclass: ساخت کلاس‌های داده‌محور با کد کمتر
# ============================================================================
# وقتی هدف کلاس عمدتاً نگهداری داده است، @dataclass بسیار کاربردی است.
# این دکوراتور می‌تواند بر اساس فیلدها متدهایی مانند __init__ و __repr__
# و __eq__ را خودکار ایجاد کند.
#
# default_factory برای مقادیر پیش‌فرض mutable مانند list ضروری است؛
# چون نباید یک لیست مشترک بین همه نمونه‌ها داشته باشیم.
#
# frozen=True باعث می‌شود انتساب مجدد به فیلدهای نمونه مجاز نباشد.
# این ویژگی معادل امنیت یا immutable عمیق نیست؛ مثلاً یک لیست داخلی همچنان
# ممکن است تغییرپذیر باشد.

@dataclass
class UserProfile:
    username: str
    email: str
    roles: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Coordinates:
    latitude: float
    longitude: float


# ============================================================================
# بخش ۱۷ ــ __slots__: کنترل ویژگی‌های قابل‌تعریف روی نمونه
# ============================================================================
# به‌صورت عادی، نمونه‌های بسیاری از کلاس‌ها یک __dict__ برای ذخیره ویژگی‌ها
# دارند. با __slots__ می‌توان مجموعه نام‌های مجاز را از قبل اعلام کرد.
#
# کاربردهای احتمالی:
#   - جلوگیری از اضافه‌شدن تصادفی ویژگی‌های جدید
#   - کاهش مصرف حافظه در تعداد بسیار زیاد نمونه‌ها (بسته به شرایط)
#
# __slots__ را صرفاً برای سرعت استفاده نکنید؛ ابتدا نیاز واقعی و اثر آن را
# اندازه‌گیری کنید. وراثت و ترکیب با کلاس‌های دیگر نیز روی رفتار آن اثر دارد.

class CompactPoint:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y


# ============================================================================
# بخش ۱۸ ــ Descriptor: کنترل پیشرفته دسترسی به ویژگی‌ها
# ============================================================================
# Descriptor شیئی است که یک یا چند متد از پروتکل زیر را پیاده‌سازی کند:
#   __get__، __set__ یا __delete__
#
# Descriptorها زیربنای بسیاری از قابلیت‌های پایتون هستند؛ از جمله property.
# در این مثال، PositiveNumber تضمین می‌کند مقدار یک ویژگی منفی نباشد.
#
# __set_name__ هنگام ساخته‌شدن کلاس، نام ویژگی‌ای را که Descriptor به آن
# متصل شده دریافت می‌کند.

class PositiveNumber:
    def __set_name__(self, owner: type, name: str) -> None:
        self.name = name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return instance.__dict__.get(self.name)

    def __set__(self, instance, value: float) -> None:
        if value <= 0:
            raise ValueError(f"{self.name} باید بزرگ‌تر از صفر باشد.")
        instance.__dict__[self.name] = value


class ProductWithDescriptor:
    price = PositiveNumber()

    def __init__(self, price: float) -> None:
        self.price = price


# ============================================================================
# بخش ۱۹ ــ Protocol: تعریف قرارداد ساختاری (Structural Typing)
# ============================================================================
# Protocol از typing برای تعریف شکل مورد انتظار یک شیء در بررسی نوع ایستا
# (Static Type Checking) استفاده می‌شود.
#
# تفاوت مهم با ABC:
#   - در ABC معمولاً وراثت صریح برای پیاده‌سازی رابط انجام می‌دهیم.
#   - در Protocol، کلاس لازم نیست از Protocol موردنظر ارث ببرد؛ کافی است
#     ساختار و اعضای لازم را داشته باشد (Structural Subtyping).
#
# ابزارهایی مثل mypy و pyright می‌توانند این قراردادها را بررسی کنند.
# @runtime_checkable در بعضی موارد امکان isinstance را فراهم می‌کند، اما
# بررسی زمان اجرا محدود است و جای type checker را نمی‌گیرد.

@runtime_checkable
class Notifier(Protocol):
    def send(self, message: str) -> str:
        ...


class EmailNotifier:
    def send(self, message: str) -> str:
        return f"ایمیل ارسال شد: {message}"


class SMSNotifier:
    def send(self, message: str) -> str:
        return f"پیامک ارسال شد: {message}"


def notify_user(notifier: Notifier, message: str) -> str:
    return notifier.send(message)


# ============================================================================
# بخش ۲۰ ــ مدیریت خطا با Exception اختصاصی در طراحی شی‌گرا
# ============================================================================
# می‌توان برای دامنه برنامه خطاهای اختصاصی تعریف کرد.
# این کار باعث می‌شود مصرف‌کننده کلاس بتواند خطاهای قابل‌انتظار را دقیق‌تر
# مدیریت کند، بدون اینکه مجبور باشد متن پیام خطا را بررسی کند.
#
# بهتر است از Exception مناسب ارث ببریم و نام خطا معنای مشخصی داشته باشد.

class InsufficientFundsError(Exception):
    """وقتی موجودی برای انجام برداشت کافی نیست."""


class InvalidAmountError(ValueError):
    """وقتی مبلغ ورودی نامعتبر است."""


# ============================================================================
# بخش ۲۱ ــ اصل‌های SOLID در طراحی شی‌گرا
# ============================================================================
# SOLID مجموعه‌ای از پنج راهنمای طراحی است که به قابل‌نگهداری‌تر شدن سیستم
# کمک می‌کنند. این اصول قانون مطلق نیستند؛ باید متناسب با اندازه و نیاز پروژه
# از آن‌ها استفاده کرد.
#
# S ــ Single Responsibility Principle:
#     هر کلاس یک مسئولیت اصلی و یک دلیل مشخص برای تغییر داشته باشد.
#
# O ــ Open/Closed Principle:
#     توسعه رفتار جدید بهتر است بدون دست‌کاری مداوم کد پایدار قبلی ممکن باشد.
#
# L ــ Liskov Substitution Principle:
#     شیء فرزند باید بتواند در جای والد استفاده شود، بدون اینکه انتظارهای
#     معتبر برنامه را خراب کند.
#
# I ــ Interface Segregation Principle:
#     رابط‌های کوچک و متمرکز بهتر از یک رابط بزرگ و اجباری هستند.
#
# D ــ Dependency Inversion Principle:
#     منطق سطح بالا بهتر است به abstraction وابسته باشد، نه جزئیات اجرایی.
#
# مثال OCP و DIP: منطق سفارش به یک شیء پرداخت با قرارداد pay وابسته است،
# نه مستقیماً به درگاه خاص.

class PaymentProcessor(Protocol):
    def pay(self, amount: Decimal) -> str:
        ...


class CardPayment:
    def pay(self, amount: Decimal) -> str:
        return f"پرداخت کارتی به مبلغ {amount} انجام شد."


class WalletPayment:
    def pay(self, amount: Decimal) -> str:
        return f"پرداخت کیف پول به مبلغ {amount} انجام شد."


class Order:
    def __init__(self, total: Decimal, payment_processor: PaymentProcessor) -> None:
        self.total = total
        self.payment_processor = payment_processor

    def checkout(self) -> str:
        if self.total <= Decimal("0"):
            raise ValueError("مبلغ سفارش باید مثبت باشد.")
        return self.payment_processor.pay(self.total)


# ============================================================================
# بخش ۲۲ ــ الگوی طراحی Strategy (استراتژی)
# ============================================================================
# Strategy یعنی خانواده‌ای از الگوریتم‌ها را پشت یک رابط مشترک قرار دهیم
# تا بتوانیم الگوریتم مناسب را در زمان اجرا انتخاب یا تزریق کنیم.
#
# در مثال زیر، روش‌های مختلف محاسبه تخفیف قابل جایگزینی‌اند.
# به جای انباشتن if/elifهای متعدد داخل کلاس سبد خرید، هر استراتژی مسئول
# منطق خودش است.

class DiscountStrategy(Protocol):
    def calculate(self, total: Decimal) -> Decimal:
        ...


class NoDiscount:
    def calculate(self, total: Decimal) -> Decimal:
        return Decimal("0")


class PercentageDiscount:
    def __init__(self, percent: Decimal) -> None:
        if not Decimal("0") <= percent <= Decimal("100"):
            raise ValueError("درصد تخفیف باید بین صفر تا صد باشد.")
        self.percent = percent

    def calculate(self, total: Decimal) -> Decimal:
        return total * self.percent / Decimal("100")


class ShoppingCart:
    def __init__(self, discount: DiscountStrategy) -> None:
        self.discount = discount
        self.items_total = Decimal("0")

    def add_item(self, price: Decimal) -> None:
        if price < Decimal("0"):
            raise ValueError("قیمت کالا نمی‌تواند منفی باشد.")
        self.items_total += price

    def final_total(self) -> Decimal:
        discount_amount = self.discount.calculate(self.items_total)
        return self.items_total - discount_amount


# ============================================================================
# بخش ۲۳ ــ الگوی Factory Method به شکل ساده
# ============================================================================
# Factory یعنی منطق ساخت شیء را در یک نقطه متمرکز کنیم تا کد مصرف‌کننده
# مجبور نباشد جزئیات انتخاب و ساخت کلاس را بداند.
#
# این مثال یک factory ساده با تابع است؛ Factory الزاماً نباید خودش یک کلاس
# پیچیده یا سلسله‌مراتب جداگانه باشد.

class Report(ABC):
    @abstractmethod
    def render(self) -> str:
        raise NotImplementedError


class PDFReport(Report):
    def render(self) -> str:
        return "گزارش با قالب PDF آماده شد."


class HTMLReport(Report):
    def render(self) -> str:
        return "گزارش با قالب HTML آماده شد."


def create_report(report_type: str) -> Report:
    normalized = report_type.strip().lower()
    if normalized == "pdf":
        return PDFReport()
    if normalized == "html":
        return HTMLReport()
    raise ValueError(f"نوع گزارش پشتیبانی نمی‌شود: {report_type}")


# ============================================================================
# بخش ۲۴ ــ الگوی Mixin
# ============================================================================
# Mixin کلاس کوچکی است که یک قابلیت قابل استفاده مجدد را به کلاس‌های دیگر
# اضافه می‌کند. معمولاً به‌تنهایی برای ساخت شیء مستقل طراحی نمی‌شود.
#
# Mixin جایگزین طراحی درست نیست. بهتر است کوچک، متمرکز و دارای وابستگی
# حداقلی باشد؛ همچنین در وراثت چندگانه باید MRO را در نظر گرفت.

class JsonLikeMixin:
    def to_dict(self) -> dict[str, object]:
        return dict(self.__dict__)


class Article(JsonLikeMixin):
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author


# ============================================================================
# بخش ۲۵ ــ Type Hints و قراردادهای نوعی در طراحی کلاس‌ها
# ============================================================================
# Type Hintها نوع مورد انتظار ورودی، خروجی و ویژگی‌ها را مستند می‌کنند.
# به‌صورت پیش‌فرض، پایتون در زمان اجرا همه آن‌ها را enforce نمی‌کند.
# ابزارهای تحلیل ایستا مثل mypy و pyright می‌توانند بسیاری از ناسازگاری‌ها
# را پیش از اجرا پیدا کنند.
#
# مثال:
#     def set_age(self, age: int) -> None:
#         ...
#
# استفاده از type hint در پروژه‌های تیمی، APIهای عمومی و کدهای بزرگ بسیار
# مفید است؛ اما بهتر است نوع‌ها دقیق و متناسب با واقعیت باشند.

class TypedCounter:
    def __init__(self, initial: int = 0) -> None:
        self._value: int = initial

    @property
    def value(self) -> int:
        return self._value

    def increment(self, step: int = 1) -> int:
        self._value += step
        return self._value


# ============================================================================
# بخش ۲۶ ــ تست واحد (Unit Test) برای کلاس‌ها
# ============================================================================
# تست واحد رفتار کوچک‌ترین بخش قابل‌آزمایش برنامه را جداگانه بررسی می‌کند.
# کتابخانه unittest همراه خود پایتون نصب است.
#
# نمونه تست‌ها در انتهای فایل اجرا می‌شوند. در پروژه واقعی، معمولاً تست‌ها
# در پوشه جداگانه‌ای مثل tests/ نگهداری می‌شوند.
#
# نکته طراحی: کلاسی که وابستگی‌هایش را از بیرون دریافت می‌کند (Dependency
# Injection)، معمولاً ساده‌تر تست می‌شود؛ مانند Order و PaymentProcessor.

import unittest


class TestOOPExamples(unittest.TestCase):
    def test_student_introduction(self) -> None:
        student = Student("Nima", 19)
        self.assertIn("Nima", student.introduce())

    def test_property_validation(self) -> None:
        product = Product("Keyboard", 100)
        with self.assertRaises(ValueError):
            product.price = -1

    def test_polymorphism(self) -> None:
        self.assertEqual(make_animal_sound(Cat()), "میو")
        self.assertEqual(make_animal_sound(Cow()), "مااا")

    def test_shape_area(self) -> None:
        self.assertAlmostEqual(Circle(2).area(), pi * 4)
        self.assertEqual(Rectangle(3, 4).area(), 12)

    def test_strategy_discount(self) -> None:
        cart = ShoppingCart(PercentageDiscount(Decimal("10")))
        cart.add_item(Decimal("200"))
        self.assertEqual(cart.final_total(), Decimal("180"))

    def test_bank_account_errors(self) -> None:
        account = BankAccount("Sara", Decimal("20"))
        with self.assertRaises(InsufficientFundsError):
            account.withdraw(Decimal("30"))


# ============================================================================
# بخش ۲۷ ــ پروژه کوچک نهایی: سیستم حساب بانکی
# ============================================================================
# این پروژه چند مفهوم را کنار هم قرار می‌دهد:
#   - کپسوله‌سازی موجودی
#   - property برای خواندن کنترل‌شده
#   - اعتبارسنجی ورودی
#   - متدهای نمونه برای واریز و برداشت
#   - Decimal برای محاسبات مالی ساده‌تر از float
#   - Exception اختصاصی
#   - Composition برای نگهداری تراکنش‌ها
#
# این مثال آموزشی است و جایگزین سیستم بانکی واقعی، پایگاه داده، احراز هویت،
# قفل‌گذاری هم‌زمانی یا ثبت مالی استاندارد نیست.

@dataclass(frozen=True)
class Transaction:
    transaction_type: str
    amount: Decimal
    balance_after: Decimal


class BankAccount:
    def __init__(self, owner: str, initial_balance: Decimal = Decimal("0")) -> None:
        if initial_balance < Decimal("0"):
            raise ValueError("موجودی اولیه نمی‌تواند منفی باشد.")
        self.owner = owner
        self._balance = initial_balance
        self._transactions: list[Transaction] = []

    @property
    def balance(self) -> Decimal:
        """موجودی فقط از مسیر خواندن در دسترس است."""
        return self._balance

    @property
    def transactions(self) -> tuple[Transaction, ...]:
        """یک نمای فقط‌خواندنی از تاریخچه تراکنش‌ها برمی‌گرداند."""
        return tuple(self._transactions)

    @staticmethod
    def _validate_amount(amount: Decimal) -> None:
        if not isinstance(amount, Decimal):
            raise TypeError("مبلغ باید از نوع Decimal باشد.")
        if amount <= Decimal("0"):
            raise InvalidAmountError("مبلغ باید بزرگ‌تر از صفر باشد.")

    def deposit(self, amount: Decimal) -> Decimal:
        self._validate_amount(amount)
        self._balance += amount
        self._transactions.append(
            Transaction("deposit", amount, self._balance)
        )
        return self._balance

    def withdraw(self, amount: Decimal) -> Decimal:
        self._validate_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError("موجودی برای برداشت کافی نیست.")
        self._balance -= amount
        self._transactions.append(
            Transaction("withdraw", amount, self._balance)
        )
        return self._balance

    def transfer_to(self, other: BankAccount, amount: Decimal) -> None:
        if not isinstance(other, BankAccount):
            raise TypeError("مقصد انتقال باید یک حساب بانکی باشد.")
        if other is self:
            raise ValueError("انتقال به همان حساب مجاز نیست.")

        # ابتدا برداشت انجام می‌شود؛ سپس واریز.
        # در یک سامانه واقعی باید این عملیات اتمیک و تراکنشی باشد.
        self.withdraw(amount)
        other.deposit(amount)

    def __str__(self) -> str:
        return f"حساب {self.owner} با موجودی {self._balance}"


# ============================================================================
# بخش ۲۸ ــ اجرای نمونه‌ها
# ============================================================================
# تعریف کلاس به‌تنهایی باعث اجرای منطق داخل متدها نمی‌شود؛ برای دیدن نتیجه
# باید شیء بسازیم و متدها را فراخوانی کنیم.
#
# شرط if __name__ == "__main__" باعث می‌شود این بخش فقط زمانی اجرا شود که
# فایل مستقیماً اجرا شده باشد، نه وقتی که آن را به‌عنوان ماژول import کنیم.

def run_examples() -> None:
    print("\n--- نمونه کلاس و شیء ---")
    student = Student("آرمان", 18.5)
    print(student.introduce())

    print("\n--- ویژگی کلاس و نمونه ---")
    employee1 = Employee("مینا", 50_000)
    employee2 = Employee("رضا", 60_000)
    print(employee1.name, employee1.company)
    print(employee2.name, employee2.company)

    print("\n--- classmethod و staticmethod ---")
    temperature = Temperature.from_fahrenheit(68)
    print("درجه سانتی‌گراد:", round(temperature.celsius, 2))
    print("اعتبار دمای صفر:", Temperature.is_valid_celsius(0))

    print("\n--- property ---")
    product = Product("مانیتور", 10_000)
    print("قیمت:", product.price)
    print("قیمت با مالیات نمونه:", product.price_with_tax)

    print("\n--- وراثت و super ---")
    dog = Dog("رکس")
    print(dog.eat())
    print(dog.bark())
    car = Car("Toyota", 4)
    print(car.describe())

    print("\n--- چندریختی ---")
    print(make_animal_sound(Cat()))
    print(make_animal_sound(Cow()))

    print("\n--- کلاس انتزاعی ---")
    shapes: list[Shape] = [Circle(3), Rectangle(4, 5)]
    for shape in shapes:
        print(type(shape).__name__, "مساحت:", round(shape.area(), 2))

    print("\n--- MRO ---")
    print("ترتیب جست‌وجو:", " -> ".join(cls.__name__ for cls in D.mro()))
    print("نتیجه زنجیره:", D().action())

    print("\n--- Composition ---")
    print(VehicleWithEngine().start())

    print("\n--- Dunder methods ---")
    book = Book("آموزش پایتون", 250)
    print(str(book))
    print("تعداد صفحه با len:", len(book))
    print("نمایش توسعه‌دهنده:", repr(book))
    print("برابری دو کتاب:", book == Book("آموزش پایتون", 250))

    print("\n--- عملگرهای سفارشی ---")
    print(Vector2D(2, 3) + Vector2D(4, 5))

    print("\n--- Context Manager ---")
    with ManagedResource() as resource:
        resource.use()

    print("\n--- Dataclass ---")
    print(UserProfile("sara", "sara@example.com", ["admin"]))
    print(Coordinates(35.7, 51.4))

    print("\n--- Descriptor ---")
    descriptor_product = ProductWithDescriptor(150)
    print("قیمت:", descriptor_product.price)

    print("\n--- Protocol ---")
    print(notify_user(EmailNotifier(), "خوش آمدید"))
    print(notify_user(SMSNotifier(), "کد تأیید"))

    print("\n--- Dependency Injection ---")
    order = Order(Decimal("250"), CardPayment())
    print(order.checkout())

    print("\n--- Strategy ---")
    cart = ShoppingCart(PercentageDiscount(Decimal("15")))
    cart.add_item(Decimal("100"))
    cart.add_item(Decimal("200"))
    print("مبلغ نهایی پس از تخفیف:", cart.final_total())

    print("\n--- Factory ---")
    print(create_report("pdf").render())
    print(create_report("html").render())

    print("\n--- Mixin ---")
    print(Article("مقدمه OOP", "علی").to_dict())

    print("\n--- پروژه حساب بانکی ---")
    account1 = BankAccount("سارا", Decimal("1000"))
    account2 = BankAccount("امیر", Decimal("200"))
    account1.deposit(Decimal("250"))
    account1.transfer_to(account2, Decimal("300"))
    print(account1)
    print(account2)
    print("تاریخچه حساب سارا:", account1.transactions)


# ============================================================================
# بخش ۲۹ ــ نقشه راه یادگیری و تمرین‌های پیشنهادی
# ============================================================================
# برای تثبیت مطالب، این ترتیب را پیشنهاد می‌کنیم:
#
# مرحله ۱: کلاس، شیء، __init__، self، ویژگی و متد
# مرحله ۲: ویژگی کلاس، انواع متد، property و کپسوله‌سازی
# مرحله ۳: وراثت، super، overriding و polymorphism
# مرحله ۴: ABC، Protocol، composition و MRO
# مرحله ۵: dunder methods، dataclass، slots و descriptor
# مرحله ۶: SOLID، dependency injection و design patterns
# مرحله ۷: تست واحد، مدیریت خطا و ساخت یک پروژه کامل
#
# تمرین‌های عملی:
#   1) کلاس LibraryBook بسازید که عنوان، نویسنده و وضعیت امانت را نگه دارد.
#   2) کلاس Library بسازید که کتاب اضافه کند، امانت بدهد و پس بگیرد.
#   3) برای کاربر کتابخانه، کلاس پایه و دو نوع کاربر با محدودیت امانت متفاوت
#      طراحی کنید؛ مراقب باشید وراثت را فقط در صورت وجود رابطه is-a به کار ببرید.
#   4) یک سیستم پرداخت با سه استراتژی کارت، کیف پول و پرداخت نقدی بنویسید.
#   5) برای کلاس‌های پروژه خود حداقل پنج تست unittest بنویسید.
#
# پرسش مهم هنگام طراحی هر کلاس:
#   «این کلاس دقیقاً چه مسئولیتی دارد و چه چیزی را باید از بیرون پنهان کند؟»
#
# پایان آموزش. بهترین روش یادگیری OOP، تغییر مثال‌ها و ساخت پروژه واقعی است.


if __name__ == "__main__":
    run_examples()
    print("\n--- اجرای تست‌های واحد ---")
    unittest.main(argv=["first-arg-is-ignored"], exit=False, verbosity=2)
