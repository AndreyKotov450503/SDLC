package by.bsuir.idealweight.view

import by.bsuir.idealweight.model.CardioModel
import by.bsuir.idealweight.model.CardioState
import by.bsuir.idealweight.model.StateListener
import jakarta.annotation.PreDestroy
import org.springframework.stereotype.Component
import org.springframework.web.context.annotation.SessionScope

@Component
@SessionScope
class CardioView(model: CardioModel) : StateListener, AutoCloseable {
    @Volatile
    private var state = CardioState()
    private val subscription = model.subscribe(this)

    override fun onStateChanged(state: CardioState) {
        this.state = state
    }

    fun snapshot(): CardioState = state

    @PreDestroy
    override fun close() = subscription.close()
}
