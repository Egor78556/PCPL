// 1. Два способа передачи координат.
let moveTuple (x, y) = (x + 1, y + 1)
let moveCurried x y = (x + 1, y + 1)
printfn "1. %A | %A" (moveTuple (2, 5)) (moveCurried 2 5)

// 2–3. Сумма целых чисел включительно.
let rec sumRange first last =
    if first > last then 0
    else first + sumRange (first + 1) last

let sumRangeTail first last =
    let rec loop current total =
        if current > last then total
        else loop (current + 1) (total + current)
    loop first 0

printfn "2–3. %d | %d | empty %d" (sumRange 1 5) (sumRangeTail 1 5) (sumRangeTail 5 1)

// 4. Автомат определяет делимость двоичного числа на 3.
// При чтении бита остаток r заменяется на (2*r + bit) mod 3.
let rec remainder0 bits =
    match bits with
    | [] -> 0
    | false :: tail -> remainder0 tail
    | true :: tail -> remainder1 tail
and remainder1 bits =
    match bits with
    | [] -> 1
    | false :: tail -> remainder2 tail
    | true :: tail -> remainder0 tail
and remainder2 bits =
    match bits with
    | [] -> 2
    | false :: tail -> remainder1 tail
    | true :: tail -> remainder2 tail

printfn "4. 110 -> %d | 100 -> %d | 101 -> %d"
    (remainder0 [true; true; false])
    (remainder0 [true; false; false])
    (remainder0 [true; false; true])

// 5. Передача лямбда-выражения в составе кортежа и отдельно.
let applyTuple (a: int, b: int, c: int, add) = add a b c
let applyCurried (a: int) (b: int) (c: int) add = add a b c
let sum = fun a b c -> a + b + c
printfn "5. %d | %d" (applyTuple (2, 3, 5, sum)) (applyCurried 2 3 5 sum)

// 6. Обобщенный кортеж и вывод типов из выражений.
let makeTuple a b c = (a, b, c)
let inferTuple a b c = (a + 1, b + 0.5, c + "!")
printfn "6. %A | %A" (makeTuple true 7 'F') (inferTuple 2 1.5 "F#")

// 7. Общая функция получает операцию на первом этапе.
let addThree add a b c = add (add a b) c
let addInts = addThree (fun a b -> a + b + 0)
let addFloats = addThree (fun a b -> a + b + 0.0)
let addStrings = addThree (fun a b -> a + b + "")
printfn "7. %d | %.2f | %s" (addInts 1 2 3) (addFloats 1.25 2.5 3.75)
    (addStrings "F" "#" "!")

// 8. Список кортежей для четных чисел.
let evenPowers =
    [ for n in 1..10 do
        if n % 2 = 0 then yield (n, n * n, n * n * n) ]
printfn "8. %A" evenPowers

// 9. Два способа проверки пустого списка. Элементы читаются через Head и Tail.
let rec squareIf (values: int list) =
    if values.IsEmpty then []
    else values.Head * values.Head :: squareIf values.Tail

let rec squareMatch : int list -> int list = function
    | [] -> []
    | values -> values.Head * values.Head :: squareMatch values.Tail

printfn "9. %A | %A" (squareIf [1; -2; 3]) (squareMatch [1; -2; 3])

// 10–12. Одинаковая обработка тремя способами.
let data = [5; -2; 4; 1; 0; 2]
let positiveEven n = n > 0 && n % 2 = 0
let square n = n * n
let names = ["first"; "second"]

let processed = List.sort (List.map square (List.filter positiveEven data))
let direct = (List.sum processed, List.fold (+) 0 processed, List.zip names processed)

let pipeProcessed = data |> List.filter positiveEven |> List.map square |> List.sort
let pipeline =
    (pipeProcessed |> List.sum,
     pipeProcessed |> List.fold (+) 0,
     pipeProcessed |> List.zip names)

let composed = List.filter positiveEven >> List.map square >> List.sort
let composition =
    ((composed >> List.sum) data,
     (composed >> List.fold (+) 0) data,
     (composed >> List.zip names) data)

printfn "10. %A" direct
printfn "11. %A" pipeline
printfn "12. %A" composition
assert (direct = pipeline && pipeline = composition)
