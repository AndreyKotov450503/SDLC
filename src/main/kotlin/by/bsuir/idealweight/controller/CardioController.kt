package by.bsuir.idealweight.controller

import by.bsuir.idealweight.dto.CardioForm
import by.bsuir.idealweight.model.CardioModel
import by.bsuir.idealweight.view.CardioView
import org.springframework.http.HttpStatus
import org.springframework.stereotype.Controller
import org.springframework.web.bind.annotation.*
import org.springframework.web.servlet.ModelAndView

@Controller
class CardioController(private val model: CardioModel, private val view: CardioView) {
    @GetMapping("/")
    fun home() = page(false)

    @GetMapping("/input")
    fun input(): ModelAndView {
        val last = view.snapshot().input
        return page(true, CardioForm(last?.age?.toString() ?: "", last?.restingPulse?.toString() ?: ""))
    }

    @PostMapping("/calculate")
    fun calculate(
        @RequestParam(defaultValue = "") age: String,
        @RequestParam(defaultValue = "") restingPulse: String,
    ): ModelAndView {
        view.snapshot()
        val form = CardioForm(age, restingPulse)
        return try {
            model.update(form.toInput())
            ModelAndView("redirect:/").apply { status = HttpStatus.SEE_OTHER }
        } catch (error: IllegalArgumentException) {
            page(true, form, error.message).apply { status = HttpStatus.BAD_REQUEST }
        }
    }

    private fun page(showInput: Boolean, form: CardioForm = CardioForm(), error: String? = null) =
        ModelAndView("index", mapOf(
            "state" to view.snapshot(), "showInput" to showInput, "form" to form, "error" to error,
        ))
}
