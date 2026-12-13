/**
 * Rymusix Android version; upstream attribution is retained in NOTICE.
 * Metrolist Project (C) 2026
 * Licensed under GPL-3.0 | See NOTICE for contributors
 */

package com.rymusix.music.models

import com.rymusix.innertube.models.YTItem
import com.rymusix.music.db.entities.LocalItem

data class SimilarRecommendation(
    val title: LocalItem,
    val items: List<YTItem>,
)
