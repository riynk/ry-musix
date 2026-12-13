package com.rymusix.innertube.models.body

import com.rymusix.innertube.models.Context
import com.rymusix.innertube.models.Continuation
import kotlinx.serialization.Serializable

@Serializable
data class BrowseBody(
    val context: Context,
    val browseId: String?,
    val params: String?,
    val continuation: String?
)
