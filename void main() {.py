void main() {

//  Выведите числа от 1 до 5 с помощью цикла `for`.
  for (int i = 1; i <= 5; i++) {
    print(i);
  }


//  С помощью цикла `for` вычислите сумму чисел от 1 до 10.
  int sum1 = 0;
  for (int i = 1; i <= 10; i++) {
    sum1 += i;
  }
  print("Сумма от 1 до 10: $sum1");


//  Выведите числа от 10 до 1 в обратном порядке с помощью `for`.
  for (int i = 10; i >= 1; i--) {
    print(i);
  }


//  Выведите все чётные числа от 2 до 20 с помощью цикла `for`.
  for (int i = 2; i <= 20; i += 2) {
    print(i);
  }


//  Начните с числа 1 и умножайте его на 2 в цикле `while`, пока результат не станет больше 100. Выведите все промежуточные значения.
  int number = 1;
  while (number <= 100) {
    print(number);
    number *= 2;
  }


//  Создайте список имён и выведите каждое имя с помощью цикла `for-in`.
  List<String> names = ["Андрей", "Ваня", "Ярик", "Да"];
  for (String name in names) {
    print(name);
  }


//  Есть список строк. Выведите каждую строку и её длину в формате: `слово (длина: N)`.
  List<String> words = ["Привет", "Да", "Пока"];
  for (String word in words) {
    print("$word (длина: ${word.length})");
  }


//  Создайте список названий городов и выведите каждый элемент с его индексом.
  List<String> cities = ["Москва", "Санкт-Петербург", "Наро-Фоминск"];
  for (int i = 0; i < cities.length; i++) {
    print("$i: ${cities[i]}");
  }


//  Создайте список чисел `[5, 10, 15, 20, 25]` и вычислите сумму всех элементов.
  List<int> numbers1 = [5, 10, 15, 20, 25];
  int sum2 = 0;
  for (int num in numbers1) {
    sum2 += num;
  }
  print("Сумма этих чисел: $sum2");


//  Создайте список чисел и найдите максимальный элемент.
  List<int> numbers2 = [3, 7, 2, 9, 5];
  int max = numbers2[0];
  for (int num in numbers2) {
    if (num > max) {
      max = num;
    }
  }
  print("Максимальное число: $max");


//  Создайте список `[1, 2, 3, 4, 5]`. Замените все чётные числа на 0.
  List<int> numbers3 = [1, 2, 3, 4, 5];
  for (int i = 0; i < numbers3.length; i++) {
    if (numbers3[i] % 2 == 0) {
      numbers3[i] = 0;
    }
  }
  print("После замены: $numbers3");

}