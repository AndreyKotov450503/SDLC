package by.bsuir.idealweight.dto

import by.bsuir.idealweight.model.CardioInput

data class CardioForm(val age: String = "", val restingPulse: String = "") {
    fun toInput() = CardioInput(parse(age, "Возраст"), parse(restingPulse, "Пульс покоя"))

    private fun parse(value: String, label: String): Int {
        require(value.trim().matches(Regex("[0-9]+"))) { "$label: введите целое число." }
        return requireNotNull(value.trim().toIntOrNull()) { "$label: слишком большое число." }
    }
}
