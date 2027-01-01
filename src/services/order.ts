import { Cart } from "types/cart";

export interface OrderPayload {
	orderId: string;
	brand: string;
	store: string;
	customerName: string;
	phone: string;
	guests: number;
	scheduledAt: string;
	items: { name: string; quantity: number; options: string }[];
	totalQuantity: number;
	totalPrice: number;
	paymentMethod: string;
	note: string;
	userId: string;
	appVersion: string;
}

const ENDPOINT: string = process.env.VITE_ORDER_ENDPOINT ?? "";
const TIMEOUT_MS = 20000;

export const isOrderEndpointReady = () => /^https:\/\/script\.google\.com\//.test(ENDPOINT);

export const createOrderId = (now = new Date()) => {
	const pad = (n: number) => n.toString().padStart(2, "0");
	const day = `${pad(now.getFullYear() % 100)}${pad(now.getMonth() + 1)}${pad(now.getDate())}`;
	const random = Math.random().toString(36).slice(2, 8).toUpperCase().padEnd(6, "0");
	return `SOL-${day}-${random}`;
};

/** 0901 234 567, +84901234567 và 84901234567 đều thành 0901234567. */
export const normalizePhone = (input: string) => {
	const digits = input.replace(/\D/g, "").replace(/^84(?=\d{9}$)/, "0");
	return /^0\d{9}$/.test(digits) ? digits : "";
};

export const toOrderItems = (cart: Cart) =>
	cart.map(({ product, options, quantity }) => ({
		name: product.fields.name,
		quantity,
		options: Object.entries(options ?? {})
			.map(([key, value]) => {
				const variant = product.fields.variants?.find((v) => v.key === key);
				const keys = Array.isArray(value) ? value : [value];
				return keys.map((k) => variant?.options?.find((o) => o.key === k)?.label ?? k).join(", ");
			})
			.filter(Boolean)
			.join("; ")
	}));

/** Content-Type text/plain để tránh preflight, vì Apps Script không trả lời OPTIONS. */
export const submitOrder = async (payload: OrderPayload) => {
	const controller = new AbortController();
	const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
	try {
		const res = await fetch(ENDPOINT, {
			method: "POST",
			headers: { "Content-Type": "text/plain;charset=utf-8" },
			body: JSON.stringify(payload),
			signal: controller.signal
		});
		const data = await res.json();
		if (!data.ok) throw new Error(data.error ?? "unknown");
	} finally {
		clearTimeout(timer);
	}
};
