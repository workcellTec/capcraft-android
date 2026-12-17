package io.github.artcraftandroid.capcraft.ui.editor.panels

/** Mensagens do motor (em inglês) traduzidas na hora de mostrar. */
private val ERROS = mapOf(
    "A blurred frame came out the wrong size." to "Um quadro desfocado saiu com o tamanho errado.",
    "A project needs a name." to "O projeto precisa de um nome.",
    "Add a video first." to "Adicione um vídeo primeiro.",
    "An export is already running." to "Já existe uma exportação em andamento.",
    "Isolate voice was cancelled." to "Isolamento de voz cancelado.",
    "Motion blur was cancelled." to "Desfoque de movimento cancelado.",
    "No pauses were found." to "Nenhuma pausa encontrada.",
    "No picture was read to follow." to "Não foi possível ler a imagem para rastrear.",
    "Optical flow was cancelled." to "Fluxo óptico cancelado.",
    "Remove flickers was cancelled." to "Remoção de cintilação cancelada.",
    "Slow the clip down first." to "Deixe o clipe mais lento primeiro.",
    "Stabilize was cancelled." to "Estabilização cancelada.",
    "That clip is gone." to "Esse clipe não existe mais.",
    "That is not a project." to "Isso não é um projeto.",
    "That project has no document." to "Esse projeto está sem o arquivo principal.",
    "That title is gone." to "Esse texto não existe mais.",
    "The clip has no picture to blur." to "O clipe não tem imagem para desfocar.",
    "The clip has no picture to steady." to "O clipe não tem imagem para estabilizar.",
    "The clip has no picture." to "O clipe não tem imagem.",
    "The clip has no sound." to "O clipe não tem som.",
    "The clip is silent." to "O clipe está sem som.",
    "The clip's file cannot be read." to "Não foi possível ler o arquivo do clipe.",
    "The clip's file is gone." to "O arquivo do clipe não existe mais.",
    "The clip's file is missing." to "O arquivo do clipe não foi encontrado.",
    "The copy was not made." to "Não foi possível criar a cópia.",
    "The new lane has no id." to "Falha ao criar a faixa.",
    "The video has no picture." to "O vídeo não tem imagem.",
    "The video under it is missing." to "O vídeo de baixo não foi encontrado.",
    "The voice model would not load." to "Não foi possível carregar o modelo de voz.",
    "There is no video to follow." to "Não há vídeo para rastrear.",
    "Tracking was cancelled." to "Rastreamento cancelado.",
    "a frame came back the wrong size" to "um quadro saiu com o tamanho errado",
    "a voice needs a name" to "a voz precisa de um nome",
    "cutout analysis cancelled" to "recorte cancelado",
    "enhance cancelled" to "melhoria cancelada",
    "enhance: nothing here could run the model" to "este celular não conseguiu rodar a melhoria",
    "export cancelled" to "exportação cancelada",
    "no microphone was found" to "nenhum microfone encontrado",
    "no take was being recorded" to "não havia gravação em andamento",
    "no video stream" to "o arquivo não tem vídeo",
    "nothing on the timeline to preview" to "nada na linha do tempo para visualizar",
    "nothing to reverse" to "nada para inverter",
    "reverse cancelled" to "inversão cancelada",
    "stabilization analysis cancelled" to "estabilização cancelada",
    "that clip is gone" to "esse clipe não existe mais",
    "that clip is not on the main track" to "esse clipe não está na faixa principal",
    "that file has no sound" to "esse arquivo não tem som",
    "the bin lost the file" to "o arquivo se perdeu",
    "the clip's file cannot be read" to "não foi possível ler o arquivo do clipe",
    "the clip's file is gone" to "o arquivo do clipe não existe mais",
    "the file did not land in the bin" to "o arquivo não foi importado",
    "the microphone has closed" to "o microfone foi fechado",
    "the open project is not a document this build can read" to "esta versão não consegue ler o projeto aberto",
    "the picture is too small to enhance" to "a imagem é pequena demais para melhorar",
    "the picture is too small to reverse" to "a imagem é pequena demais para inverter",
    "the project has no timeline to preview" to "o projeto não tem linha do tempo",
    "the recording thread stopped before the microphone opened" to "não foi possível abrir o microfone",
    "the timeline has no lanes" to "a linha do tempo não tem faixas",
    "this template holds a document this build cannot read" to "esta versão não consegue ler este modelo",
)

private val INGLES = Regex("\\b(the|not|no|could|cannot|is|was|failed|to|of|a|an)\\b", RegexOption.IGNORE_CASE)
private val PORTUGUES = Regex("[ãõçáéíóúâêô]|\\b(não|de|para|um|uma|foi)\\b", RegexOption.IGNORE_CASE)

fun traduzErro(mensagem: String): String = ERROS[mensagem]
    ?: if (INGLES.containsMatchIn(mensagem) && !PORTUGUES.containsMatchIn(mensagem)) "Algo deu errado." else mensagem

private val ACENTOS = Regex("\\p{Mn}+")

private fun semAcento(texto: String) = java.text.Normalizer.normalize(texto, java.text.Normalizer.Form.NFD).replace(ACENTOS, "")

/** Busca que ignora acentos e maiúsculas: "transicao" acha "Transição". */
fun acha(texto: String, busca: String): Boolean = semAcento(texto).contains(semAcento(busca), ignoreCase = true)
