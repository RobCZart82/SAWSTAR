// SPDX-License-Identifier: MIT
#pragma once
#include <array>
#include <cstdint>
#include <limits>

namespace sawstar {
// Audio-thread only. Match at delivery time, after sorting offsets and resets.
// Prefer exact matches. Only bridge missing IDs for a single host press.
class HostNotes {
  struct Press { int id, key, velocity; };
  std::array<Press, 2048> active_{};
  std::array<std::uint32_t, 2048> anonymous_{};
  std::size_t size_ = 0;

public:
  void Clear() noexcept { size_ = 0; anonymous_.fill(0); }

  bool Accept(int status, int note, int value, int id, int* restore = nullptr) noexcept {
    if (restore) *restore = 0;
    const int kind = status & 0xf0, channel = status & 15;
    if (kind == 0xb0 && (note == 120 || note == 123)) {
      for (int i = 0; i < 128; ++i) anonymous_[channel * 128 + i] = 0;
      std::size_t kept = 0;
      for (std::size_t i = 0; i < size_; ++i)
        if (active_[i].key / 128 != channel) active_[kept++] = active_[i];
      size_ = kept;
    }
    if (kind != 0x80 && kind != 0x90) return true;
    if (note < 0 || note > 127 || value < 0 || value > 127) return false;
    const int key = channel * 128 + note;
    const bool down = kind == 0x90 && value > 0;
    auto& count = anonymous_[key];
    if (id == -1 && (down || count)) {
      if (down) {
        if (count == std::numeric_limits<std::uint32_t>::max()) return false;
        ++count;
      } else {
        --count;
      }
      return true;
    }
    std::size_t match = size_, latest = size_, previous = size_;
    for (std::size_t i = 0; i < size_; ++i) {
      if (active_[i].key != key) continue;
      previous = latest;
      latest = i;
      if (active_[i].id == id) match = i;
    }
    if (!down) {
      if (id == -1 && previous == size_) match = latest;
      if (match == size_) {
        if (latest != size_ || count != 1) return false;
        --count;
        return true;
      }
      if (restore && !count && match == latest && previous != size_)
        *restore = active_[previous].velocity;
      // Stable removal preserves press order across other channels and CCs.
      for (std::size_t i = match + 1; i < size_; ++i) active_[i-1] = active_[i];
      --size_;
      return true;
    }
    // Never forward an untrackable press that could leave a stuck voice.
    if (match != size_ || size_ == active_.size()) return false;
    active_[size_++] = {id, key, value};
    return true;
  }
};
} // namespace sawstar
