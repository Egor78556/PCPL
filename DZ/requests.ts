// Тип операции определяет, какие данные с ней передаются.
type RequestEvent =
    | { kind: "opened"; id: number; subject: string }
    | { kind: "closed"; id: number };

type ServiceRequest = { subject: string; closed: boolean };

function summarize(events: readonly RequestEvent[]): Map<number, ServiceRequest> {
    const requests = new Map<number, ServiceRequest>();

    for (const event of events) {
        switch (event.kind) {
            case "opened":
                // Повторное открытие того же идентификатора считается ошибкой.
                if (requests.has(event.id)) {
                    throw new Error(`Заявка №${event.id} уже зарегистрирована`);
                }
                requests.set(event.id, { subject: event.subject, closed: false });
                break;

            case "closed": {
                // Проверяем состояние до его изменения.
                const request = requests.get(event.id);
                if (request === undefined || request.closed) {
                    throw new Error(`Заявка №${event.id} не открыта`);
                }
                requests.set(event.id, { ...request, closed: true });
                break;
            }

            default: {
                // Если появится новый вид события, tsc потребует добавить ветку.
                const unexpected: never = event;
                throw new Error(`Неизвестное событие: ${JSON.stringify(unexpected)}`);
            }
        }
    }

    return requests;
}

const journal: RequestEvent[] = [
    { kind: "opened", id: 101, subject: "Настроить проектор" },
    { kind: "opened", id: 102, subject: "Проверить микрофон" },
    { kind: "closed", id: 101 },
];

console.log("Состояние заявок");
for (const [id, request] of summarize(journal)) {
    const status = request.closed ? "закрыта" : "открыта";
    console.log(`№${id} ${request.subject} — ${status}`);
}

try {
    summarize([{ kind: "closed", id: 999 }]);
} catch (error) {
    if (!(error instanceof Error)) throw error;
    console.log(`Проверка ошибки: ${error.message}`);
}
