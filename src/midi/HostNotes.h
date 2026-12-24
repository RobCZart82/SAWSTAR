// SPDX-License-Identifier: MIT
#pragma once
#include <array>
#include <cstdint>
#include <limits>

namespace sawstar {
// Audio-thread only. Match at delivery time, after sorting offsets and resets.
// Anonymous MIDI uses separate counts so it cannot consume a tagged or GUI press.
class HostNotes {
  struct Press { int id, key; };
  std::array<Press, 2048> active_{};
  std::array<std::uint32_t, 2048> anonymous_{};
  std::size_t size_ = 0;

public:
  void Clear() noexcept { size_ = 0; anonymous_.fill(0); }

  bool Accept(int status, int note, int value, int id) noexcept {
    const int kind = status & 0xf0, channel = status & 15;
    if (kind == 0xb0 && (note == 120 || note == 123)) {
      for (int i = 0; i < 128; ++i) anonymous_[channel * 128 + i] = 0;
      for (std::size_t i = size_; i > 0; --i)
        if (active_[i-1].key / 128 == channel) active_[i-1] = active_[--size_];
    }
    if (kind != 0x80 && kind != 0x90) return true;
    if (note < 0 || note > 127 || value < 0 || value > 127) return false;
    const int key = channel * 128 + note;
    const bool down = kind == 0x90 && value > 0;
    if (id == -1) {
      auto& count = anonymous_[key];
      if (down) {
        if (count == std::numeric_limits<std::uint32_t>::max()) return false;
        ++count;
      } else {
        if (!count) return false;
        --count;
      }
      return true;
    }
    for (std::size_t i = 0; i < size_; ++i) {
      if (active_[i].id != id || active_[i].key != key) continue;
      if (down) return false;
      active_[i] = active_[--size_];
      return true;
    }
    // Never forward an untrackable press that could leave a stuck voice.
    if (!down || size_ == active_.size()) return false;
    active_[size_++] = {id, key};
    return true;
  }
};
} // namespace sawstar
