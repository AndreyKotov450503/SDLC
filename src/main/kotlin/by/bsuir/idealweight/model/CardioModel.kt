package by.bsuir.idealweight.model

import by.bsuir.idealweight.service.KarvonenCalculator
import org.springframework.stereotype.Component
import org.springframework.web.context.annotation.SessionScope

@Component
@SessionScope
class CardioModel(private val calculator: KarvonenCalculator) {
    private var state = CardioState()
    private val listeners = linkedSetOf<StateListener>()

    @Synchronized
    fun snapshot(): CardioState = state

    @Synchronized
    fun update(input: CardioInput) {
        val result = calculator.calculate(input)
        state = CardioState(state.revision + 1, input, result)
        listeners.toList().forEach { listener ->
            try { listener.onStateChanged(state) }
            catch (_: Exception) { listeners.remove(listener) }
        }
    }

    @Synchronized
    fun subscribe(listener: StateListener): AutoCloseable {
        listeners.add(listener)
        try { listener.onStateChanged(state) }
        catch (error: Exception) { listeners.remove(listener); throw error }
        return AutoCloseable { unsubscribe(listener) }
    }

    @Synchronized
    private fun unsubscribe(listener: StateListener) { listeners.remove(listener) }
}
