function intent(text) {
  const lowered = text.toLowerCase();
  if (lowered.includes("contest")) return "contestacao";
  if (lowered.includes("saldo")) return "saldo";
  return "humano";
}

module.exports = { intent };
