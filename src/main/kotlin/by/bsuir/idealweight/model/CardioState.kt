package by.bsuir.idealweight.model

data class CardioInput(val age: Int, val restingPulse: Int)
data class CardioResult(val maximumPulse: Int, val reserve: Int, val startingPulse: Int, val targetPulse: Int)
data class CardioState(val revision: Long = 0, val input: CardioInput? = null, val result: CardioResult? = null)

fun interface StateListener {
    fun onStateChanged(state: CardioState)
}
