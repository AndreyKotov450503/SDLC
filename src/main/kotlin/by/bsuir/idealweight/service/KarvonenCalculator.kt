package by.bsuir.idealweight.service

import by.bsuir.idealweight.model.CardioInput
import by.bsuir.idealweight.model.CardioResult
import org.springframework.stereotype.Service
import kotlin.math.roundToInt

@Service
class KarvonenCalculator {
    fun calculate(input: CardioInput): CardioResult {
        require(input.age in 18..100) { "Возраст должен быть от 18 до 100 лет." }
        require(input.restingPulse in 30..120) { "Пульс покоя должен быть от 30 до 120 уд/мин." }
        val maximumPulse = 220 - input.age
        require(input.restingPulse < maximumPulse) { "Пульс покоя должен быть ниже расчётного максимального пульса." }
        val reserve = maximumPulse - input.restingPulse
        val startingPulse = (input.restingPulse + reserve * 0.4).roundToInt()
        val targetPulse = (input.restingPulse + reserve * 0.6).roundToInt()
        return CardioResult(maximumPulse, reserve, startingPulse, targetPulse)
    }
}
