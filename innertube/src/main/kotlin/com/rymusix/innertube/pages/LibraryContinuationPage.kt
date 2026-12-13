package com.rymusix.innertube.pages

import com.rymusix.innertube.models.YTItem

data class LibraryContinuationPage(
    val items: List<YTItem>,
    val continuation: String?,
)
